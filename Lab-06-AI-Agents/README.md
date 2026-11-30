# Lab 06 — Building a Tool-Using AI Agent with Ollama

**Status:** Environment installed and imports verified; Part A calculator implemented, Windows execution pending.

## Objective
Build a local tool-using agent, extend it with persistent memory and Lab 05 RAG, integrate authenticated calendar tools. Scope is Parts A–D inclusive only.

## Lab sheet roadmap

- Part A: Calculator GUI automation using Ollama, LangChain, PyAutoGUI and PyGetWindow; extend with date/time, Notepad, file search, file creation and system information.
- Part B: SQLite memory with calculator and memory search.
- Part C: RAG search using Lab 05 knowledge base.
- Part D: Google Calendar schedule and event creation using Google authentication.
- Part E: Docker-hosted n8n, local Ollama and calendar tools.
- Final exercise: Chat, RAG, calendar availability and approved creation, Sheets student records, Docs, Gmail.

## Environment setup (Windows PowerShell)

Run from this directory. Reuse the existing Ollama installation and llama3.2:3b model. Create a separate Python 3.12 environment to avoid changing the verified Lab 05 environment.

```powershell
ollama list
py -3.12 -m venv agent_env
.\agent_env\Scripts\Activate.ps1
python -m pip install langchain langchain-ollama pyautogui pygetwindow psutil
python -m pip freeze > requirements.txt
python -c "import langchain, langchain_ollama, pyautogui, pygetwindow, psutil; print('Agent dependencies imported successfully')"
```

psutil is an additional dependency for system memory information. Local file tools will use a dedicated test directory rather than assuming the example D: drive exists. Real Google actions will require separate OAuth authorization and explicit approval; use synthetic student records. Never commit secrets, private records, credentials or token caches.

## Evidence

[Actual setup transcript](results/environment-setup.txt): llama3.2:3b and qwen3 embedding listed, dependencies installed and imports passed; pip upgraded to 26.3. Freeze generated locally; actual file not yet supplied.

## Part A — Calculator

[Calculator agent source](src/calculator_agent.py). Uses ChatOllama.bind_tools, a bounded tool-call loop, a restricted binary expression parser, and actual Windows Calculator keyboard automation. No eval, shell commands derived from model output, or arbitrary keystrokes. Open Calculator in Standard mode, keep the desktop unlocked, and do not change focus during execution. Move the mouse to the top-left corner to trigger PyAutoGUI's fail-safe if needed.

```powershell
python src/calculator_agent.py "Calculate 25 × 4"
```

Expected: tool call with 25*4, Calculator display 100. Decimal result is computed independently; GUI display is not automatically read or verified. Capture the real display and terminal trace. If the model does not call the tool, or the GUI cannot focus, report the actual result. Diagnostic only: `python src/calculator_agent.py "25*4" --direct` bypasses the LLM and does not count as an agent test.

Part A extensions, B, C and D remain pending. No n8n/Docker setup required.
