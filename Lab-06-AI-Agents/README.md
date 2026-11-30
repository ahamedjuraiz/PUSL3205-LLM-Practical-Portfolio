# Lab 06 — Building a Tool-Using AI Agent with Ollama

**Status:** Parts A–D core practical demonstrated; Calendar UI and dependency freeze verified; nine screenshot files present; student review pending.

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

[Actual setup transcript](results/environment-setup.txt): llama3.2:3b and qwen3 embedding listed, dependencies installed and imports passed; pip upgraded to 26.3. Final [requirements.txt](requirements.txt) supplied and verified: 70 pinned packages, ten direct requirements match.

## Part A — Calculator

[Calculator agent source](src/calculator_agent.py). Uses ChatOllama.bind_tools, a bounded tool-call loop, a restricted binary expression parser, and actual Windows Calculator keyboard automation. No eval, shell commands derived from model output, or arbitrary keystrokes. Open Calculator in Standard mode, keep the desktop unlocked, and do not change focus during execution. Move the mouse to the top-left corner to trigger PyAutoGUI's fail-safe if needed.

```powershell
python src/calculator_agent.py "Calculate 25 × 4"
```

Expected: tool call with 25*4, Calculator display 100, display_verified true. Initial student screenshot showed two LLM calls with expression 25*4, independent Decimal result 100 and display_verified false. Windows Calculator history/display instead showed 5 × 4 = 20. This is a GUI execution failure, despite correct tool selection and arithmetic. First digit apparently missed; exact cause unverified. V2 avoids relaunching an existing Calculator, allows longer focus/clear/typing delays, verifies the first operand through clipboard copy, then verifies actual result against Decimal. Clipboard text is restored, but other clipboard formats may be lost. English Standard mode required. Windows retest passed: actual display and independent result both 100, display_verified true. Capture the real display and terminal trace. If the model does not call the tool, or the GUI cannot focus, report the actual result. Diagnostic only: `python src/calculator_agent.py "25*4" --direct` bypasses the LLM and does not count as an agent test.

[Initial failure evidence](results/calculator-v1-observation.md). [V2 success evidence](results/calculator-v2-observation.md). Part A extensions tested; Parts B–D demonstrated below. No n8n/Docker setup required.

## Part A — Multiple tools

Use `src/multi_tool_agent.py` with the verified calculator, date/time, Notepad, file search, file creation and system information. The agent registers six tools with Ollama and limits each request to one tool execution. Notepad creates a unique text file inside the sandbox and launches Notepad with that file instead of injecting arbitrary keystrokes. Visual confirmation remains necessary. File search and creation are confined to the Lab 06 sandbox; creation refuses overwrites. No arbitrary command execution. The lab's example D: drive is replaced with a local disposable sandbox. Do not run with sensitive files or concurrently modify sandbox paths. Five new tools successfully tested; calculator focus failed in multi-tool test.

```powershell
python src/create_test_files.py
python src/multi_tool_agent.py "Calculate 25 times 4"
python src/multi_tool_agent.py "What is the date today?"
python src/multi_tool_agent.py "Open Notepad and write Hello Students"
python src/multi_tool_agent.py "Find all PDF files in the sandbox root"
python src/multi_tool_agent.py "Create a file called test.txt in the sandbox root with Hello World"
python src/multi_tool_agent.py "Show my computer specifications"
```

Check actual tool calls and results. Verify Notepad visually and inspect test.txt. Use a new filename for repeat creation tests; do not overwrite existing files. Actual results are preserved below.

### Multi-tool execution and correction

Six correct tool selections; five successful tool executions. Calculator could not obtain focus and explicitly sent no keys; the agent nevertheless supplied 100, which is mathematically correct but not a verified tool result. Calculator displayed the earlier result 100, not proof of this invocation. Date/time returned local offset +05:30; Notepad displayed Hello Students and file contents verified; search found both generated PDF fixtures; test.txt read-back was Hello World; system tool reported Windows 11 build 26200, Intel Family 6 Model 142, 4 physical/8 logical cores and 15.6 GiB RAM. Exact reason for the automatic focus failure is unknown. The student chose to retain the tested V2 implementation rather than pursue V3. All six tools demonstrated successful execution across the standalone and multi-tool tests, not in a single six-tool run. The proposed V3 changes were not tested and have been reverted.

[Actual structured results](results/multi-tool-tests-v1.json). No further calculator retest required for the agreed lab scope.

## Part B — SQLite memory

[Memory agent](src/memory_agent.py) registers the existing calculator and a parameterized SQLite memory-search tool. An explicit `My name is ...` statement stores the name deterministically when memory is enabled. Each command starts a new process. Introductions and disabled recall now use deterministic no-tool handling; enabled recall uses LLM-selected memory_search and the SQLite result. The contrast tests persistent storage rather than chat history. Use fictional Alex, not sensitive personal data. The local database is ignored by Git. SQLite is included in Python; no additional installation required.

```powershell
python src/memory_agent.py --no-memory "My name is Alex."
python src/memory_agent.py --no-memory "What is my name?"
python src/memory_agent.py "My name is Alex."
python src/memory_agent.py "What is my name?"
```

Expected: the disabled agent cannot recall Alex; the enabled agent stores Alex and uses memory_search on a later invocation. All four tests passed on separate local invocations; no unintended tool calls. The memory tool supports explicit name facts only for storage, not automatic full conversation memory.

### Initial tool-selection error and correction

Student screenshot of two identical disabled-memory introduction requests (`My name is Alex.`) shows nothing was stored, but each unexpectedly invoked Calculator with expression `10+5`. Actual display and independent result were both 15, verified true. These were unintended actions, not successful memory tests. The original v1 exposed Calculator on every prompt. V2 gates tool availability by explicit intent: introductions and disabled recall use deterministic responses without an LLM tool call; enabled name recall exposes only memory_search; explicit supported arithmetic exposes only calculator. Model must select the correct tool and arguments; result is rendered from verified tool output. No modification to Calculator V2. The corrected routing passed all four Windows tests. Screenshot repository presence verified.

[Actual Part B test results](results/memory-v2-tests.json). The student screenshot and transcript confirm enabled name recall via memory_search, while disabled recall returned unknown. Database bytes not independently inspected.

## Part C — RAG-powered agent

[Integrated agent](src/rag_agent.py) exposes Calculator and Memory Search through the tested Part B routing, and RAG Search for other knowledge-base requests. It invokes the existing Lab 05 dense RAG CLI in its existing `rag_env` using fixed executable/script paths; no shell interpolation or new dependencies. The original test uses the exact 24-chunk Group 1 manifest signature. A post-experiment compatibility check permits a rebuilt signature only when all 24 logical chunk texts and the configuration match historical evidence. The model selects the RAG tool; the original question is passed unchanged, and the answer is rendered directly from the Lab 05 result with ranked evidence. The sample corpus is fictional. The RAG route is the fallback for non-memory/non-arithmetic queries; it is not general-purpose intent classification.

```powershell
python src/rag_agent.py "What prerequisite is required for DS301?"
python src/rag_agent.py "What is the tuition fee for international students?"
python src/rag_agent.py "What is my name?"
```

Expected: DS201, appropriate abstention, Alex. Use the existing Lab 05 directory and persistent index; no reindex required if the original manifest matches. On a fresh machine, generate and ingest the Group 1 PDFs using the Lab 05 setup before Part C. Keep the original comparison JSON available: the rebuilt-index verifier uses it as the reference. Optional calculator test uses the existing GUI tool. Initial Part C test: 2/3 passed. DS301 was rejected before retrieval because the required valid tool call was not produced. Exact model output was not logged. The tuition fee question invoked rag_search successfully and abstained with five retrieved chunks; name recall correctly invoked memory_search. V2 preserves valid model calls and uses a clearly logged deterministic read-only RAG fallback when the model call is absent or invalid. It does not execute model-supplied arguments, does not change Lab 05, and never applies this fallback to Calculator or future calendar writes. V2 retest passed. The rejected model call selected rag_search but provided an unexpected q argument. The explicit read-only fallback invoked rag_search with no arguments, using the original question. Dense retrieval returned five chunks with the correct prerequisite at rank 1 (academic_handbook.pdf page 2); answer DS201 Statistical Learning, retrieval 3.2262 s, RAG total 16.5621 s. The answer omitted explicit S1 citation. These timings exclude outer routing. Combined with the earlier successful unsupported-question and memory tests, Part C is demonstrated across versions; not all three retested on V2. Calculator demonstrated in Part A; not separately retested through Part C.


[Initial Part C test results](results/rag-agent-v1-tests.json).


[Successful V2 retest](results/rag-agent-v2-test.json).

### Rebuilt-index compatibility (post-experiment)

The previously tested exact-signature path is retained. The new mismatch path calls Lab 05's `verify_group1_index.py` inside `rag_env` and rejects altered text, missing records, different pages or changed configuration. Five offline checks of the pure verifier passed using historical report data and simulated rebuilt records. Fresh Windows integration and vector equality are unverified; do not claim the new branch was part of the original live tests. No rerun is needed on the existing verified student index.

## Part D — Google Calendar

[Calendar agent](src/calendar_agent.py) uses desktop OAuth, Calendar API event scope and Asia/Colombo timezone. A separate command selects read or creation mode, and the model is offered only the relevant tool. Read-only fallback is logged; creation requires exact model arguments and an explicit YES confirmation. No write fallback. No guest invitations. Use a dedicated test calendar if possible and keep credentials.json/token.json local and ignored. Calendar ID can be set in LAB06_CALENDAR_ID; default primary. The API key alone cannot authorize private calendar reads/writes.

Setup: create a Google Cloud project, enable Calendar API, configure Google Auth platform branding and audience (External testing and add own test user for personal accounts), create a Desktop app OAuth client, save downloaded JSON locally as credentials.json. Install `python -m pip install -r requirements-calendar.in` and refresh requirements.txt. Run `python src/calendar_agent.py today` to authorize and test schedule. Creation command: `python src/calendar_agent.py create --title "Lab 06 test event" --start YYYY-MM-DDTHH:MM --end YYYY-MM-DDTHH:MM` with future local times; check preview before YES. Verify event in Calendar and avoid exposing private event details or tokens in evidence. Desktop OAuth and actual Calendar API read verified on 2026-11-30: model selected today_schedule with empty arguments; primary calendar, Asia/Colombo, status ok, zero events. Initial Anaconda installation mistake corrected by using agent_env; pip check passed. OAuth test-user access denial and API accessNotConfigured errors preceded successful authorization/read. No credentials, authorization URLs, codes or private account details preserved. Event creation passed: the model selected create_event with exact requested arguments; user typed YES following preview; actual API returned status ok and created true for Lab 06 Test Event, 1 December 2026, 10:00–10:30 Asia/Colombo (04:30–05:00 UTC). No fallback. Event identifier omitted from structured evidence. Actual Calendar UI confirmed by subsequent screenshot. Cancellation branch not tested. Anaconda dependency conflict not independently repaired.

References: https://developers.google.com/workspace/calendar/api/quickstart/python and https://developers.google.com/workspace/calendar/api/v3/reference/events/insert .


[Sanitized Calendar read evidence](results/calendar-schedule-test.json).

[Sanitized Calendar creation evidence](results/calendar-create-test.json).

### Visual evidence: Google Calendar integration

![Created Google Calendar test event](screenshots/09-google-calendar-event.png)

*Existing screenshot confirming the test event in Google Calendar at the requested local time.*

## Observations and learning outcomes

- Tool selection and execution are distinct: the Calculator initially displayed 20 despite the model reporting 100, then V2 verified its actual display against independent arithmetic. Focus failure remained intermittent in the six-tool agent.
- SQLite persisted a fictional name across separate invocations; disabled memory did not recall the name. Explicit routing prevented unrelated arithmetic calls.
- RAG integration reused the evaluated 24-chunk Lab 05 dense index. Invalid model arguments triggered a restricted read-only fallback; correct answer and abstention were demonstrated across versions. Explicit source attribution was not always generated.
- Google Calendar required OAuth test-user authorization and enabled API access. The authenticated read returned zero events; creation required exact arguments and explicit approval before a successful API insert.
- These tests demonstrate implementation and debugging, not general production reliability. Part C calculator was not separately retested, cancellation branch not exercised, full final dependency freeze inspected, and all nine screenshot files are present. Parts E and the final exercise are outside the student-confirmed scope. Student should review these observations before submission.

## Final dependency and Calendar display check

Final student-supplied Windows agent_env freeze: 70 pinned packages; all ten direct requirements and versions match requirements.in and requirements-calendar.in. Original UTF-16 file (2812 bytes, SHA-256 808acc422538fec01470460e747e03b0e1f1ca0c78ecab06dd62beb5e77e3193) normalized to UTF-8/LF without changing pins. Student previously reported pip check: No broken requirements found. Fresh installation not independently tested. Lab 05 RAG uses its separate environment. Calendar insert returned success; subsequent UI screenshot displayed GMT and visible hours from 07:00, while the event starts 04:30 GMT. Subsequent student screenshot confirms the actual Google Calendar event on Tuesday 1 December 2026, 10:00–10:30 AM, with GMT+5:30 shown. The earlier empty-looking view used GMT and excluded 04:30 AM from its visible hours. The corrected display matches the API result; no duplicate insert needed. Original screenshot inspected and GitHub blob matches the supplied screenshot at screenshots/09-google-calendar-event.png. No credential or authorization information preserved.

[Verification record](results/dependency-verification.md).

[Calendar UI verification](results/calendar-create-test.json) · [Screenshot evidence index](screenshots/README.md).

### Final screenshot verification

All nine PNG filenames and nonzero sizes verified in the GitHub tree at commit `752144622e5c17cfcedd25ca3f20df48bf5bd54d`. Screenshots 05–09 match previously recorded original or prepared-file Git blob hashes. Screenshots 02 and 03 have different byte hashes from their earlier conversation copies; exact identity of these and screenshots 01 and 04 is not established. The prior conversation screenshots and structured results remain the basis for the technical observations. Current tree contains no matching credentials.json, token.json, client_secret*.json or agent_memory.sqlite3 filenames; this filename check is not a full secret scan.

### Final audit clarification

Reopened repository binary and visually checked screenshots 01–04 on 30 November 2026; all show the expected failure or successful test corresponding to the recorded results. Exact original byte identity for 01–04 remains unestablished; screenshots 05–09 match recorded original/prepared hashes.

The student confirmed on 30 November 2026 that the required scope is Parts A–D only. The original lab sheet also includes Part E/n8n and a final intelligent university assistant exercise; these are outside the student-confirmed scope. No independent lecturer statement was supplied. Calendar tools are implemented in a separate explicit-mode script, not a single autonomous agent with every earlier tool registered simultaneously. No new event or test run was required for this documentation review.
