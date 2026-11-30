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
import pyperclip
import pygetwindow as gw
from langchain_core.messages import HumanMessage, SystemMessage, ToolMessage
from langchain_core.tools import tool
from langchain_ollama import ChatOllama

MODEL = "llama3.2:3b"
pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.30
CALCULATOR_VERSION = "v3-focus-recovery"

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
    # Avoid restarting an already open Calculator while it is being focused.
    if not any(w.title.strip().casefold() == "calculator" for w in gw.getWindowsWithTitle("Calculator")):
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
                time.sleep(1.0)
                active = gw.getActiveWindow()
                if active and active == window:
                    return window
            except Exception:
                pass
        time.sleep(0.25)
    print("Automatic Calculator focus failed. Click the existing Calculator window now; waiting up to 20 seconds.", flush=True)
    deadline = time.monotonic() + 20
    while time.monotonic() < deadline:
        active = gw.getActiveWindow()
        if active and active.title.strip().casefold() == "calculator" and not active.isMinimized:
            time.sleep(0.9)
            if gw.getActiveWindow() == active:
                return active
        time.sleep(0.25)
    raise RuntimeError("Calculator focus not established. No keys sent.")

def ensure_focus(window):
    if gw.getActiveWindow() != window:
        raise RuntimeError("Calculator lost focus; stopped before sending more keys.")

def read_display(window):
    """Copy the Calculator display only, not arbitrary active-window text."""
    ensure_focus(window)
    sentinel = "__lab06_calculator_pending__"
    pyperclip.copy(sentinel)
    ensure_focus(window)
    pyautogui.hotkey("ctrl", "c")
    deadline = time.monotonic() + 3
    while time.monotonic() < deadline:
        copied = pyperclip.paste().strip()
        if copied != sentinel:
            # English decimal point and optional thousands separators.
            normalized = copied.replace("\u2212", "-")
            if not re.fullmatch(r"[+-]?(?:\d+|\d{1,3}(?:,\d{3})+)(?:\.\d+)?(?:[eE][+-]?\d+)?", normalized, re.ASCII):
                raise RuntimeError("Calculator did not copy a supported numeric display.")
            return Decimal(normalized.replace(",", ""))
        time.sleep(0.15)
    raise RuntimeError("Calculator display copy timed out; inspect the window manually.")

def send_keys(window, keys):
    for character in keys:
        ensure_focus(window)
        pyautogui.write(character)
        time.sleep(0.35)

@tool
def calculator(expression: str) -> str:
    """Open Windows Calculator and perform one arithmetic operation, e.g. 25*4. Input must be two numbers and one operator."""
    left, op, right, expected = parse_expression(expression)
    window = focus_calculator()
    old_text = pyperclip.paste()
    try:
        ensure_focus(window)
        pyautogui.press("esc")
        time.sleep(0.9)
        send_keys(window, left)
        first = read_display(window)
        if first != Decimal(left):
            return json.dumps({"status": "error", "expression": left + op + right,
                               "display_verified": False, "first_operand_display": str(first),
                               "note": "First operand differs; stopped before applying operator."})
        send_keys(window, op + right)
        ensure_focus(window)
        pyautogui.press("enter")
        time.sleep(0.9)
        displayed = read_display(window)
        target = Decimal(expected)
        # Allow rounding in non-terminating division, not in exact operations.
        verified = (displayed == target) if op != "/" else abs(displayed-target) <= max(abs(target)*Decimal("1e-12"), Decimal("1e-12"))
        return json.dumps({"status": "ok" if verified else "error",
                           "expression": left + op + right,
                           "calculator_display": str(displayed),
                           "independent_decimal_result": expected,
                           "display_verified": verified})
    finally:
        # Restore previous clipboard text; non-text clipboard formats are not preserved.
        pyperclip.copy(old_text)

def run_agent(question):
    llm = ChatOllama(model=MODEL, temperature=0, num_gpu=0, num_ctx=4096,
                     num_predict=256).bind_tools([calculator])
    messages = [
        SystemMessage(content="You are a calculator agent. For a calculation, call calculator exactly once with the numerical expression. Use * for multiplication and / for division. After the tool returns, summarize its result and do not call it again. Report the calculator_display as the result only if display_verified is true. Otherwise report that verification failed. Do not invent tool success."),
        HumanMessage(content=question),
    ]
    used = False
    verified_result = None
    for _ in range(3):
        reply = llm.invoke(messages)
        messages.append(reply)
        if not reply.tool_calls:
            print("Agent:", reply.content)
            print("Tool invoked:", used)
            print("GUI verification passed:", verified_result is not None)
            if verified_result is not None:
                print("Verified Calculator result:", verified_result)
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
                    payload = json.loads(result)
                    if payload.get("display_verified") is True:
                        verified_result = payload["calculator_display"]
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
    print("Calculator version:", CALCULATOR_VERSION)
    print("Model:", MODEL)
    print("LangChain-Ollama:", version("langchain-ollama"))
    if args.direct:
        print("Direct diagnostic (not an agent test):", calculator.invoke({"expression": args.question}))
    else:
        run_agent(args.question)

if __name__ == "__main__":
    main()
