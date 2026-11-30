# Portfolio audit and submission readiness

Audit date: 30 November 2026. Based on the original practical assignment brief, all six original lab sheets, GitHub tree and documentation, executed notebooks, supplied execution evidence and personal Drive metadata. Historical outputs were preserved. This is an evidence checklist, not a predicted grade or lecturer approval.

## Assessment alignment

| Criterion | Weight | Evidence and remaining risk |
|---|---:|---|
| Completion | 30% | Lab 01 all 8 tasks; Lab 02 group concept/presentation; Lab 03 all 11 tasks (Gradio optional); Lab 04 all 8 listed items (7/8 duplicated); Lab 05 local RAG and Group 1 implementation/evaluation; Lab 06 A–D demonstrated. Lab 06 A–D scope confirmed by student on 30 November 2026. Lab 05 live group demo remains unconfirmed; no further improvements requested. |
| Practical application and accuracy | 30% | Original executed notebook outputs, recorded benchmark and agent tool traces. Correctness, errors, limitations and improvements documented. No claims of universal performance or all tests passing simultaneously. |
| Documentation and evidence | 20% | Six lab READMEs, per-lab task checklists, original notebook charts, presentation, model archives, 16 local Lab 05/06 screenshots, dependency snapshots and structured evidence. Original Lab 01 runtime ZIP and Lab 02 prompt history not available; original Lab 02 script text preserved. |
| Observations and reflection | 10% | Per-lab observations and learning outcomes, [final reflection and AI assistance declaration](Final-Reflection.md). Student confirmed reflection review; declaration supplied by student. |
| Organization and presentation | 10% | One private repo, six lab directories and progressive commit history. 173 relative Markdown links checked across all 44 pre-audit Markdown files, no missing targets. Lecturer access remains unconfirmed. |

## Task-level index

| Laboratory | Task verification | Main remaining limitation |
|---|---|---|
| [Lab 01](Lab-01-Machine-Learning/README.md) | [Eight tasks](Lab-01-Machine-Learning/assessment-checklist.md) | Original runtime ZIP unavailable; actual executed notebook and charts preserved. |
| [Lab 02](Lab-02-LLM-Everyday-Life/README.md) | [Product and presentation requirements](Lab-02-LLM-Everyday-Life/assessment-checklist.md) | Historical development prompts/model and presentation duration unconfirmed; individual contribution omitted at student's request. Supplemental LLM review is new, not original group evidence. |
| [Lab 03](Lab-03-Tiny-Transformer/README.md) | [Eleven tasks](Lab-03-Tiny-Transformer/assessment-checklist.md) | Optional Gradio deferred; CPU-only small experiment; archive restricted. |
| [Lab 04](Lab-04-Fine-Tune/README.md) | [Fine-tuning tasks](Lab-04-Fine-Tune/assessment-checklist.md) | LoRA rather than optional QLoRA; small dataset, poor unknown-policy abstention. Supplementary semantic review not independent. |
| [Lab 05](Lab-05-RAG-Pipeline/README.md) | [Baseline and Group 1 requirements](Lab-05-RAG-Pipeline/assessment-checklist.md) | Group live demonstration/membership unconfirmed; synthetic corpus, assistant answer review and single-run comparison. |
| [Lab 06](Lab-06-AI-Agents/README.md) | [Parts A–D](Lab-06-AI-Agents/assessment-checklist.md) | Separate intent-gated scripts; calculator not separately retested through Part C, event cancellation untested. Student confirmed the required scope is A–D on 30 November 2026; Part E and final exercise excluded. No independent lecturer statement was supplied. |

## Evidence and integrity checks

- Repository was private at audit; 175 blobs and 32 directories in pre-audit tree. GitHub commit listing returned 58 commits after the first two audit improvements; evidence is not a single final upload. Original notebook code outputs and historical results retained.
- Three main notebooks contain 11, 9 and 9 executed code cells respectively, no saved error outputs; setup notebook also executed.
- Original EcoReward presentation matches GitHub blob; full extracted original script now linked. The original DOCX binary remains outside GitHub.
- Both original local ZIPs passed CRC integrity and SHA-256 checks again. Drive metadata confirms exact file sizes: [Lab 03](Lab-03-Tiny-Transformer/model/README.md) 1,597,658 bytes and [Lab 04](Lab-04-Fine-Tune/model/README.md) 7,352,997 bytes. The Drive copies and containing folder are owner-only; remote bytes not independently downloaded and rehashed.
- All seven Lab 05 screenshot blobs match recorded local originals. Lab 06 screenshots 05–09 match recorded original/prepared hashes; screenshots 01–04 visually reopened and consistent, but original-byte identity not verified.
- All 17 Python source scripts inspected for obvious reproducibility and safety concerns. The new logical chunk verifier passed five offline checks against historical data and simulated records. Fresh Windows/Ollama/Chroma execution not performed. Historical model behavior and recorded limitations are preserved.
- Current repository tree has no known credential/token/database filenames. Ignore rules cover local credentials, tokens, virtual environments and databases. This is not a comprehensive secret or Git history scan. Previously removed group identifiers may remain in historical commits; keep private and do not rewrite history without explicit approval.

## Low-effort improvements applied

1. Supplementary semantic evaluation of all 18 Lab 04 answers, preserving the original keyword metric.
2. Renderable Mermaid architecture, updated machine details and more precise Lab 05 observations; safe separate paths for reproduced benchmark outputs and scores.
3. Lab 06 rebuilt-index compatibility, validating logical contents against all 24 historical chunks if the byte-derived PDF signature differs.
4. Full Lab 02 script transcription and a clearly dated supplemental LLM-assisted design review; no reconstructed historical prompt claims.
5. Updated screenshot verification and model archive metadata, organized cross-lab navigation and finalized evidence-based reflection with student-supplied AI assistance declaration.

## Submission gates (student action)

- Scope decision resolved by student on 30 November 2026: Lab 06 requires Parts A–D only. No further Lab 06 implementation is planned.
- Lab 05 improvement work closed by student on 30 November 2026. Preserve existing evidence and documented limitations; group live demonstration/membership remain unconfirmed, not claimed as completed.
- Final reflection review confirmed by student; declaration of AI assistance added verbatim. Independent review of assistant-scored answers and original Lab 02 development prompts remain unverified.
- Invite the lecturer to the private [GitHub repository](https://github.com/ahamedjuraiz/PUSL3205-LLM-Practical-Portfolio) and grant Viewer access to the [Drive folder containing both model archives](https://drive.google.com/drive/folders/1Pv3HNIBNUF1UE7FW0sbzzIPQipuutgeY). Verify their ability to open the materials. No permission changes made in this audit.
- Submit the GitHub URL through DLE. The deadline and any AI disclosure rules must be checked in DLE or lecturer instructions; not specified in the supplied brief.

Do not rerun all experiments, duplicate the test Calendar event, make the repo public, or overwrite original evidence merely to improve appearance. No additional experimental runs are required for the work already demonstrated unless the lecturer requires missing tasks.
