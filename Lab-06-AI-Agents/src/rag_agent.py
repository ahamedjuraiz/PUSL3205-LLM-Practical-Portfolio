"""Part C: intent-gated agent with Calculator, SQLite memory and Lab 05 RAG."""
import argparse
import json
import os
import re
import subprocess
from pathlib import Path

from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.tools import tool
from langchain_ollama import ChatOllama
from calculator_agent import MODEL, parse_expression
from memory_agent import run as run_memory

LAB05 = Path(__file__).resolve().parents[2] / "Lab-05-RAG-Pipeline"
RAG_PYTHON = LAB05 / "rag_env" / "Scripts" / "python.exe"
RAG_SCRIPT = LAB05 / "src" / "rag_pipeline.py"
MANIFEST = LAB05 / "chroma_db" / "manifest.json"
EXPECTED_SIGNATURE = "d96ee0b7f287216b02d83b874879a1628d0d21dc57fd45a378f130ae1f0b0d3c"

def is_memory_or_calculator(question):
    if re.fullmatch(r"My name is ([A-Za-z][A-Za-z .'-]{0,59})[.!]?", question, re.I):
        return True
    if re.fullmatch(r"(?:what(?: is|'s) my name|do you remember my name|tell me my name)[?.!]?", question, re.I):
        return True
    expression = re.sub(r"^(?:calculate|compute|what is)\s+", "", question, flags=re.I).rstrip("?.!")
    for words, symbol in [(r"\b(?:times|multiplied by)\b","*"),(r"\bdivided by\b","/"),(r"\bplus\b","+"),(r"\bminus\b","-")]:
        expression = re.sub(words, symbol, expression, flags=re.I)
    try:
        parse_expression(expression)
        return True
    except ValueError:
        return False

def run_rag(question):
    @tool
    def rag_search() -> str:
        """Search the existing fictional university knowledge base and answer the current question from retrieved passages."""
        for path in (RAG_PYTHON, RAG_SCRIPT, MANIFEST):
            if not path.is_file():
                raise FileNotFoundError(f"Missing Lab 05 dependency: {path}")
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        if manifest.get("chunks") != 24:
            raise RuntimeError("Lab 05 must use the 24-chunk Group 1 index.")
        # PDF regeneration may change file IDs and therefore byte-based signatures.
        # For a different signature, require exact logical chunk/configuration agreement.
        if manifest.get("signature") != EXPECTED_SIGNATURE:
            verifier = LAB05 / "src" / "verify_group1_index.py"
            checked = subprocess.run([str(RAG_PYTHON), str(verifier)], cwd=str(LAB05),
                                     env=dict(os.environ, PYTHONIOENCODING="utf-8"),
                                     capture_output=True, encoding="utf-8", timeout=120, check=False)
            if checked.returncode != 0:
                raise RuntimeError("Rebuilt Group 1 verification failed: " + checked.stderr[-1500:])
            verdict = json.loads(checked.stdout)
            if verdict.get("status") != "ok" or verdict.get("signature") != manifest.get("signature"):
                raise RuntimeError("Unexpected rebuilt-index verification response.")
            print("Rebuilt index: all 24 historical chunk texts and settings verified.", flush=True)
        # Fixed executable and script; the original user question is a single argument.
        # Reuse the existing environment, avoiding conflicting dependency installations.
        env = dict(os.environ, PYTHONIOENCODING="utf-8")
        completed = subprocess.run([str(RAG_PYTHON), str(RAG_SCRIPT), "--", question],
                                   cwd=str(LAB05), env=env, capture_output=True,
                                   encoding="utf-8", timeout=240, check=False)
        if completed.returncode != 0:
            raise RuntimeError("Lab 05 RAG process failed: " + completed.stderr[-1500:])
        data = json.loads(completed.stdout)
        if data.get("question") != question or data.get("method") != "dense":
            raise RuntimeError("Unexpected RAG output.")
        return json.dumps({"status":"ok", "index_signature":manifest["signature"], **data}, ensure_ascii=False)

    llm = ChatOllama(model=MODEL, temperature=0, num_gpu=0, num_ctx=4096,
                     num_predict=256).bind_tools([rag_search])
    reply = llm.invoke([
        SystemMessage(content="For this knowledge-base request call rag_search exactly once, without arguments. The tool uses the original user question. Do not answer from your own knowledge."),
        HumanMessage(content=question)
    ])
    if len(reply.tool_calls) == 1 and reply.tool_calls[0]["name"] == "rag_search" and reply.tool_calls[0]["args"] == {}:
        print("Tool selection: model", flush=True)
        print("Tool call:", json.dumps(reply.tool_calls[0], ensure_ascii=False), flush=True)
    else:
        # The existing intent gate authorizes only read-only knowledge retrieval here.
        # Never execute malformed model arguments or fall back to a GUI/write tool.
        print("Tool selection: deterministic read-only fallback", flush=True)
        print("Rejected model tool calls:", json.dumps(reply.tool_calls, ensure_ascii=False), flush=True)
        print("Tool call (fallback): rag_search({})", flush=True)
    try:
        data = json.loads(rag_search.invoke({}))
    except Exception as exc:
        print("Tool error:", type(exc).__name__, str(exc))
        return
    print("Tool result:", json.dumps(data, ensure_ascii=False, indent=2))
    # Preserve the Lab 05 generator's answer rather than paraphrase it with another LLM.
    print("Agent:", data["answer"])
    print("Tool invoked: True")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("question")
    parser.add_argument("--no-memory", action="store_true")
    args = parser.parse_args()
    question = args.question.strip()
    if not question or len(question) > 1000:
        parser.error("Provide a question of 1–1000 characters.")
    print("RAG agent version: v2-read-only-fallback")
    print("Model:", MODEL)
    if is_memory_or_calculator(question):
        print("Route: Part B memory/calculator")
        run_memory(question, not args.no_memory)
    else:
        print("Route: Lab 05 RAG")
        run_rag(question)

if __name__ == "__main__":
    main()
