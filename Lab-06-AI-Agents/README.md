# Lab 06 — Building a Tool-Using AI Agent with Ollama

**Status:** Setup planned; no execution results yet.

## Objective
Build a local tool-using agent, extend it with persistent memory and Lab 05 RAG, integrate authenticated calendar tools, and implement an n8n university assistant workflow.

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

Pending local execution. Record authentic console outputs, screenshots, dependency snapshot, workflow exports and limitations. No results claimed in advance.
