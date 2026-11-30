# Lab 06 screenshot evidence

All nine PNG filenames and nonzero sizes verified in the GitHub tree at commit `752144622e5c17cfcedd25ca3f20df48bf5bd54d`. Screenshots 05–09 match previously recorded original or prepared-file Git blob hashes. Screenshots 02 and 03 have different byte hashes from their earlier conversation copies; exact identity of these and screenshots 01 and 04 is not established. The prior conversation screenshots and structured results remain the basis for the technical observations. Current tree contains no matching credentials.json, token.json, client_secret*.json or agent_memory.sqlite3 filenames; this filename check is not a full secret scan.

| Screenshot | Evidence |
|---|---|
| [01-calculator-v1-failure.png](01-calculator-v1-failure.png) | Original Calculator GUI mismatch |
| [02-calculator-v2-success.png](02-calculator-v2-success.png) | Successful Calculator V2 test |
| [03-multi-tool-tests.png](03-multi-tool-tests.png) | Five successful tools and intermittent focus failure |
| [04-memory-v1-failure.png](04-memory-v1-failure.png) | Unintended calculator call |
| [05-memory-v2-success.png](05-memory-v2-success.png) | Persistent SQLite memory contrast |
| [06-rag-agent.png](06-rag-agent.png) | Additional successful RAG fallback test: retrieval 4.37 s, pipeline 28.31 s |
| [07-calendar-schedule.png](07-calendar-schedule.png) | Cropped successful schedule read, excluding authorization URL |
| [08-calendar-event-creation.png](08-calendar-event-creation.png) | Approved Calendar event creation |
| [09-google-calendar-event.png](09-google-calendar-event.png) | Calendar UI shows the correct local date and time |

No new event creation needed. Keep OAuth secrets, tokens and authorization URLs out of the repository.

Reopened repository binary and visually checked screenshots 01–04 on 30 November 2026; all show the expected failure or successful test corresponding to the recorded results. Exact original byte identity for 01–04 remains unestablished; screenshots 05–09 match recorded original/prepared hashes.
