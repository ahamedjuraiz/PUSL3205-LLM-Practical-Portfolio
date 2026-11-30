"""Part A extension: six bounded local tools, selected by Llama 3.2."""
import argparse
import json
import os
import platform
import subprocess
import time
from datetime import datetime
from pathlib import Path

import psutil
import pyautogui
import pygetwindow as gw
import pyperclip
from langchain_core.messages import HumanMessage, SystemMessage, ToolMessage
from langchain_core.tools import tool
from langchain_ollama import ChatOllama
from calculator_agent import calculator, MODEL

ROOT = Path(__file__).resolve().parents[1] / "sandbox"

def sandbox_path(relative: str) -> Path:
    ROOT.mkdir(exist_ok=True)
    root = ROOT.resolve()
    candidate = Path(relative)
    if candidate.is_absolute() or candidate.drive or ".." in candidate.parts:
        raise ValueError("Only paths relative to the Lab 06 sandbox are allowed.")
    target = (root / candidate).resolve()
    if not target.is_relative_to(root):
        raise ValueError("Path outside sandbox.")
    return target

@tool
def date_time() -> str:
    """Return the current local date, time, and UTC offset."""
    return json.dumps({"status": "ok", "local_datetime": datetime.now().astimezone().isoformat()})

@tool
def notepad(text: str) -> str:
    """Open Windows Notepad and display the supplied text in a new sandbox text file."""
    if not text or len(text) > 2000:
        raise ValueError("Text must contain 1–2000 characters.")
    # A unique file avoids overwriting prior work or typing into another window.
    import uuid
    target = sandbox_path("notepad-" + uuid.uuid4().hex[:12] + ".txt")
    with target.open("x", encoding="utf-8") as stream:
        stream.write(text)
    subprocess.Popen(["notepad.exe", str(target)])
    return json.dumps({"status": "ok", "file": target.name,
                       "text_verified": target.read_text(encoding="utf-8") == text,
                       "notepad_launch_requested": True,
                       "note": "Verify the Notepad display visually."})

@tool
def file_search(directory: str = ".", extension: str = ".pdf", name: str = "") -> str:
    """Find files by extension or name substring inside a relative sandbox directory."""
    folder = sandbox_path(directory)
    if not folder.is_dir():
        raise ValueError("Directory does not exist.")
    if len(extension) > 20 or len(name) > 100:
        raise ValueError("Search filter too long.")
    extension = extension.lower().strip()
    if extension and not extension.startswith("."):
        extension = "." + extension
    matches = []
    scanned = 0
    for current, dirs, files in os.walk(folder, followlinks=False):
        dirs[:] = [d for d in dirs if not (Path(current)/d).is_symlink() and (Path(current)/d).resolve().is_relative_to(ROOT.resolve())]
        for filename in files:
            scanned += 1
            if scanned > 10000:
                return json.dumps({"status":"partial","matches":matches,"note":"Scan limit reached."})
            path = Path(current)/filename
            if path.is_symlink() or not path.resolve().is_relative_to(ROOT.resolve()):
                continue
            if (not extension or path.suffix.lower() == extension) and name.casefold() in filename.casefold():
                matches.append(str(path.relative_to(ROOT.resolve())))
                if len(matches) == 100:
                    return json.dumps({"status":"partial","matches":matches,"note":"Result limit reached."})
    return json.dumps({"status":"ok","matches":sorted(matches),"count":len(matches)})

@tool
def file_create(filename: str, content: str, directory: str = ".") -> str:
    """Create a new .txt file with supplied text in an existing sandbox directory. Never overwrite."""
    if not filename or len(filename)>100 or Path(filename).name != filename or Path(filename).suffix.lower() != ".txt":
        raise ValueError("Supply a plain .txt filename.")
    if len(content)>10000:
        raise ValueError("Content exceeds 10000 characters.")
    target = sandbox_path(str(Path(directory)/filename))
    with target.open("x", encoding="utf-8") as stream:
        stream.write(content)
    return json.dumps({"status":"ok","file":str(target.relative_to(ROOT.resolve())),
                       "content_verified":target.read_text(encoding="utf-8")==content})

@tool
def system_information() -> str:
    """Return OS, processor, logical cores, physical cores, and installed RAM."""
    return json.dumps({"status":"ok","os":platform.platform(),"processor":platform.processor() or "Unavailable",
                       "logical_cores":psutil.cpu_count(),"physical_cores":psutil.cpu_count(logical=False),
                       "ram_gib":round(psutil.virtual_memory().total/(1024**3),2)})

TOOLS = [calculator,date_time,notepad,file_search,file_create,system_information]
TOOL_MAP = {t.name:t for t in TOOLS}

def run_agent(question: str):
    llm = ChatOllama(model=MODEL,temperature=0,num_gpu=0,num_ctx=4096,num_predict=256).bind_tools(TOOLS)
    messages = [SystemMessage(content="You are a local tool-using assistant. For a supported task call the relevant tool exactly once. Use relative sandbox paths: '.' means sandbox root. Preserve exact user text and filenames. For file searches by name without an extension set extension to an empty string. For calculations use two numbers and one operator, e.g. 25*4. After a tool result summarize it, do not call another tool. Never claim an operation succeeded if the tool reports an error or display verification failed. Notepad launch must be confirmed visually."),
                HumanMessage(content=question)]
    called = False
    for _ in range(3):
        reply = llm.invoke(messages)
        messages.append(reply)
        if not reply.tool_calls:
            print("Agent:",reply.content)
            print("Tool invoked:",called)
            return
        for call in reply.tool_calls:
            print("Tool call:",json.dumps(call,ensure_ascii=False),flush=True)
            if called or call["name"] not in TOOL_MAP:
                result = json.dumps({"status":"error","error":"Only one registered tool call allowed."})
            else:
                called = True
                try:
                    result = TOOL_MAP[call["name"]].invoke(call["args"])
                except Exception as exc:
                    result = json.dumps({"status":"error","error":str(exc)})
            print("Tool result:",result,flush=True)
            payload = json.loads(result)
            if payload.get("status") == "error" or (call["name"] == "calculator" and payload.get("display_verified") is not True):
                print("Agent: Tool execution failed or could not be verified. No successful result claimed.")
                print("Tool invoked:",called)
                return
            messages.append(ToolMessage(content=str(result),tool_call_id=call["id"]))
    print("Stopped: iteration limit.")

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("question")
    args=parser.parse_args()
    print("Model:",MODEL)
    run_agent(args.question)

if __name__ == "__main__":
    main()
