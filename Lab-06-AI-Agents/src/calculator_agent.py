"""Part A: one real Windows Calculator tool with a bounded LLM tool loop."""
import argparse
import json
import operator
import re
import subprocess
import time
from decimal import Decimal
from importlib.metadata import version

import pyautogui
import pygetwindow as gw
from langchain_core.messages import HumanMessage, SystemMessage, ToolMessage
from langchain_core.tools import tool
from langchain_ollama import ChatOllama

MODEL = "llama3.2:3b"
pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.15

def parse_expression(expression):
    """Accept only two nonnegative numbers and one binary arithmetic operator."""
    expression = expression.replace("×", "*").replace("÷", "/").replace("−", "-").strip()
    match = re.fullmatch(r"(\d{1,6}(?:\.\d{1,4})?)\s*([+*/-])\s*(\d{1,6}(?:\.\d{1,4})?)", expression, re.ASCII)
    if not match:
        raise ValueError("Use two numbers (up to six integer digits) and one of + - * /.")
    left, op, right = match.groups()
    if op == "/" and Decimal(right) == 0:
        raise ValueError("Division by zero.")
    value = {"+": operator.add, "-": operator.sub, "*": operator.mul, "/": operator.truediv}[op](Decimal(left), Decimal(right))
    return left, op, right, str(value)

def focus_calculator():
    subprocess.Popen(["calc.exe"])
    deadline = time.monotonic() + 12
    while time.monotonic() < deadline:
        for window in gw.getWindowsWithTitle("Calculator"):
            if window.title.strip().casefold() != "calculator":
                continue
            try:
                if window.isMinimized:
                    window.restore()
                if gw.getActiveWindow() != window:
                    window.activate()
                time.sleep(0.35)
                active = gw.getActiveWindow()
                if active and active == window:
                    return window
            except Exception:
                pass
        time.sleep(0.25)
    raise RuntimeError("Could not focus Windows Calculator. Open it in Standard mode and retry. No keys sent.")

def ensure_focus(window):
    if gw.getActiveWindow() != window:
        raise RuntimeError("Calculator lost focus; stopped before sending more keys.")

@tool
def calculator(expression: str) -> str:
    """Open Windows Calculator and perform one arithmetic operation, e.g. 25*4. Input must be two numbers and one operator."""
    left, op, right, expected = parse_expression(expression)
    window = focus_calculator()
    ensure_focus(window)
    pyautogui.press("esc")
    for character in left + op + right:
        ensure_focus(window)
        pyautogui.write(character, interval=0.07)
    ensure_focus(window)
    pyautogui.press("enter")
    return json.dumps({"gui_keys_sent": True, "expression": left + op + right,
                       "independent_decimal_result": expected,
                       "display_verified": False,
                       "note": "Inspect the actual Calculator display; screen contents were not read."})

def run_agent(question):
    llm = ChatOllama(model=MODEL, temperature=0, num_gpu=0, num_ctx=4096,
                     num_predict=256).bind_tools([calculator])
    messages = [
        SystemMessage(content="You are a calculator agent. For a calculation, call calculator exactly once with the numerical expression. Use * for multiplication and / for division. After the tool returns, summarize its result and do not call it again. Never claim the GUI display was verified. Do not invent tool success."),
        HumanMessage(content=question),
    ]
    used = False
    for _ in range(3):
        reply = llm.invoke(messages)
        messages.append(reply)
        if not reply.tool_calls:
            print("Agent:", reply.content)
            print("Tool invoked:", used)
            if not used:
                print("No real calculator execution occurred.")
            return
        for call in reply.tool_calls:
            print("Tool call:", json.dumps(call, ensure_ascii=False), flush=True)
            if used or call["name"] != calculator.name:
                result = "Tool rejected: only one calculator call is allowed."
            else:
                used = True
                try:
                    result = calculator.invoke(call["args"])
                except Exception as exc:
                    result = f"Tool error: {type(exc).__name__}: {exc}"
            print("Tool result:", result, flush=True)
            messages.append(ToolMessage(content=str(result), tool_call_id=call["id"]))
    print("Stopped: maximum agent iterations reached.")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("question", help="Natural-language calculation request")
    parser.add_argument("--direct", action="store_true", help="Diagnostic only: bypass LLM and supply an arithmetic expression")
    args = parser.parse_args()
    print("Model:", MODEL)
    print("LangChain-Ollama:", version("langchain-ollama"))
    if args.direct:
        print("Direct diagnostic (not an agent test):", calculator.invoke({"expression": args.question}))
    else:
        run_agent(args.question)

if __name__ == "__main__":
    main()
