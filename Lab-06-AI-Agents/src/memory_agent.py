"""Part B: SQLite-backed explicit facts and an LLM memory-search tool."""
import argparse
import json
import re
import sqlite3
from pathlib import Path

from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.tools import tool
from langchain_ollama import ChatOllama
from calculator_agent import calculator, MODEL, parse_expression

DB = Path(__file__).resolve().parents[1] / "sandbox" / "agent_memory.sqlite3"

def connect():
    DB.parent.mkdir(exist_ok=True)
    conn = sqlite3.connect(DB)
    conn.execute("CREATE TABLE IF NOT EXISTS facts (key TEXT PRIMARY KEY, value TEXT NOT NULL)")
    conn.commit()
    return conn

def save_fact(key, value):
    with connect() as conn:
        conn.execute("INSERT INTO facts(key,value) VALUES(?,?) ON CONFLICT(key) DO UPDATE SET value=excluded.value",
                     (key, value))

@tool
def memory_search(key: str) -> str:
    """Retrieve an explicitly saved fact by key, such as name for the user's name."""
    key = key.strip().casefold()
    with connect() as conn:
        row = conn.execute("SELECT value FROM facts WHERE key = ?", (key,)).fetchone()
    return json.dumps({"status": "ok", "key": key, "found": row is not None,
                       "value": row[0] if row else None}, ensure_ascii=False)

def run(question, enabled):
    # Deterministic intent gate: a greeting or memory question cannot expose the GUI calculator.
    question = question.strip()
    match = re.fullmatch(r"My name is ([A-Za-z][A-Za-z .'-]{0,59})[.!]?", question, re.IGNORECASE)
    if match:
        value = match.group(1).strip().rstrip(".")
        if enabled:
            save_fact("name", value)
            print("Memory saved:", json.dumps({"key":"name","value":value}))
        else:
            print("Memory disabled: nothing stored.")
        print("Agent:", f"Nice to meet you, {value}!")
        print("Tool invoked: False")
        return

    recall = bool(re.fullmatch(r"(?:what(?: is|'s) my name|do you remember my name|tell me my name)[?.!]?", question, re.IGNORECASE))
    if recall and not enabled:
        print("Agent: I do not know your name.")
        print("Tool invoked: False")
        return

    # Accept only explicit binary arithmetic requests. No arbitrary GUI action on other text.
    expression = re.sub(r"^(?:calculate|compute|what is)\s+", "", question, flags=re.IGNORECASE).rstrip("?.!")
    expression = re.sub(r"\b(?:times|multiplied by)\b", "*", expression, flags=re.IGNORECASE)
    expression = re.sub(r"\b(?:divided by)\b", "/", expression, flags=re.IGNORECASE)
    expression = re.sub(r"\bplus\b", "+", expression, flags=re.IGNORECASE)
    expression = re.sub(r"\bminus\b", "-", expression, flags=re.IGNORECASE)
    try:
        left, op, right, _ = parse_expression(expression)
        authorized_expression = left + op + right
    except ValueError:
        authorized_expression = None

    if recall:
        tools = [memory_search]
        instruction = "Call memory_search exactly once with key 'name'. Do not guess the name."
    elif authorized_expression is not None:
        tools = [calculator]
        instruction = f"Call calculator exactly once with expression {authorized_expression}."
    else:
        print("Agent: This lab agent supports explicit name storage, name recall and basic binary calculations.")
        print("Tool invoked: False")
        return

    llm = ChatOllama(model=MODEL, temperature=0, num_gpu=0, num_ctx=4096,
                     num_predict=256).bind_tools(tools)
    reply = llm.invoke([SystemMessage(content=instruction), HumanMessage(content=question)])
    if len(reply.tool_calls) != 1 or reply.tool_calls[0]["name"] != tools[0].name:
        print("Agent: No valid tool call selected. No action performed.")
        print("Tool invoked: False")
        return
    call = reply.tool_calls[0]
    print("Tool call:", json.dumps(call, ensure_ascii=False), flush=True)
    args = call["args"]
    try:
        if recall:
            if args != {"key": "name"}:
                raise ValueError("Unexpected memory key.")
        else:
            if set(args) != {"expression"}:
                raise ValueError("Unexpected calculator arguments.")
            l, o, rr, _ = parse_expression(args["expression"])
            if l + o + rr != authorized_expression:
                raise ValueError("Expression differs from the requested calculation.")
    except (ValueError, TypeError) as exc:
        print("Agent: Rejected tool arguments:", str(exc))
        print("Tool invoked: False")
        return

    try:
        result = tools[0].invoke(args)
        payload = json.loads(result)
    except Exception as exc:
        print("Tool error:", type(exc).__name__, str(exc))
        print("Tool invoked: True")
        return
    print("Tool result:", result, flush=True)
    if recall:
        print("Agent:", "Your name is " + payload["value"] + "." if payload["found"] else "I do not know your name.")
    elif payload.get("display_verified") is True:
        print("Agent: Verified Calculator result:", payload["calculator_display"])
    else:
        print("Agent: Calculator execution failed or was not verified.")
    print("Tool invoked: True")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("question")
    parser.add_argument("--no-memory", action="store_true", help="Do not store or retrieve persistent facts")
    args = parser.parse_args()
    print("Memory agent version: v2-intent-gated")
    print("Model:", MODEL)
    print("Memory:", "disabled" if args.no_memory else "enabled")
    run(args.question, not args.no_memory)
