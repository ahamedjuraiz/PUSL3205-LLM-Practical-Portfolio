# PUSL3205 — Large Language Models and Generative AI

Individual practical portfolio | Academic year 2026/2027

This repository documents six laboratory activities through executed notebooks, source code, original evidence, observations and learning outcomes. Start with the relevant lab below.

## Key results at a glance

| Lab | Main outcome |
|---|---|
| 01 — Sentiment analysis | TF-IDF + Linear SVM: **86.20% test accuracy** and 86.15% positive-class F1 across 594 held-out reviews. |
| 02 — Everyday AI | EcoReward: student-ID-based sustainability reward concept, visual mock-up and original group presentation. |
| 03 — Tiny Transformer | Trained a custom 114,176-parameter causal Transformer on CPU; best validation character perplexity **11.6748**. |
| 04 — Fine-tuning | LoRA on Tesla T4 with **0.4508% trainable parameters**; supplementary semantic review: 2/15 to 9/15 correct answerable questions. Unknown-question abstention worsened. |
| 05 — RAG | Compared dense, BM25 + rank fusion and cross-encoder reranking using 20 questions and **60 generated answers** on a fictional university corpus. Dense and reranking tied at 97.06% weighted answer correctness in the assistant review. |
| 06 — AI agents | Demonstrated desktop tools, SQLite memory, RAG retrieval and approved Google Calendar event creation, with actual execution evidence for Parts A–D. |

Results reflect the recorded experimental conditions, not production performance. See the individual laboratories for evaluation methods, failures and limitations.

## Laboratory index

| Session | Activity | Task checks / evidence |
|---|---|---|
| 01 | [Sentiment Analysis Using Traditional Machine Learning](Lab-01-Machine-Learning/README.md) | [8 tasks](Lab-01-Machine-Learning/assessment-checklist.md) · [Results](Lab-01-Machine-Learning/results/README.md) |
| 02 | [AI in Everyday Challenges — EcoReward](Lab-02-LLM-Everyday-Life/README.md) | [Checklist](Lab-02-LLM-Everyday-Life/assessment-checklist.md) · [Original presentation](Lab-02-LLM-Everyday-Life/screenshots/EcoReward_Presentation.pptx) |
| 03 | [Developing a Tiny Transformer](Lab-03-Tiny-Transformer/README.md) | [11 tasks](Lab-03-Tiny-Transformer/assessment-checklist.md) · [Results](Lab-03-Tiny-Transformer/results/README.md) · [Model archive](Lab-03-Tiny-Transformer/model/README.md) |
| 04 | [Fine-Tuning an LLM using LoRA](Lab-04-Fine-Tune/README.md) | [Checklist](Lab-04-Fine-Tune/assessment-checklist.md) · [Results](Lab-04-Fine-Tune/results/README.md) · [Model archive](Lab-04-Fine-Tune/model/README.md) |
| 05 | [RAG Architecture](Lab-05-RAG-Pipeline/README.md) | [Checklist](Lab-05-RAG-Pipeline/assessment-checklist.md) · [Technical report](Lab-05-RAG-Pipeline/advanced-rag/technical-report.md) · [Screenshots](Lab-05-RAG-Pipeline/screenshots/README.md) |
| 06 | [Tool-Using AI Agents — Parts A–D](Lab-06-AI-Agents/README.md) | [Checklist](Lab-06-AI-Agents/assessment-checklist.md) · [Screenshots](Lab-06-AI-Agents/screenshots/README.md) |

## Portfolio overview

- [Final reflection and declaration of AI assistance](Final-Reflection.md)
- [Colab runtime verification notebook](setup/colab-check.ipynb)

The core scope demonstrated comprises Labs 01–05 and Lab 06 Parts A–D. The student confirmed on 30 November 2026 that Lab 06 is limited to A–D; Part E and the final exercise are outside the confirmed scope. The student also closed further Lab 05 improvements; the existing implementation and evidence are retained, with group live demonstration unconfirmed. The Lab 02 original product-development prompts are unconfirmed. See the individual laboratory documentation for evidence and limitations.

## Coursework brief and assessment requirements

Based on the *PUSL3205 Large Language Models and Generative AI — Practical Assignment Brief, 2026/2027* (pp. 1–4).

The individual practical assessment requires a single, progressively maintained GitHub repository demonstrating practical implementation, experimentation and understanding of the concepts introduced during the laboratory sessions, including prompt engineering, LLM exploration, fine-tuning, retrieval-augmented generation and agents.

### Laboratory documentation

Each laboratory is documented in a separate folder, addressing the six components specified in the brief:

| Required component | Purpose |
|---|---|
| Laboratory session | Identify the laboratory number and title. |
| Objective | Explain the purpose of the activity. |
| Tasks and implementation | Record the code, commands, configurations and procedures used. |
| Results and evidence | Present relevant outputs, screenshots and experimental results. |
| Observations | Discuss results, challenges and important findings. |
| Learning outcomes | Summarise the knowledge and practical skills gained. |

The task checklists linked in the laboratory index map individual requirements to the relevant implementation and evidence. They supplement the laboratory documentation.

### Marking rubric

| Assessment criterion | Weight |
|---|---:|
| Completion of Laboratory Activities | 30% |
| Practical Application and Accuracy | 30% |
| Documentation and Supporting Evidence | 20% |
| Observations and Reflection | 10% |
| Repository Organisation and Presentation | 10% |
| **Total** | **100%** |

### Submission requirements

- Maintain one organised individual repository with separate laboratory folders and relevant Markdown documentation, source code, notebooks and supporting evidence.
- Update the repository progressively throughout the module.
- Include a final reflection summarising the practical knowledge and skills gained.
- Ensure the lecturer has the necessary access permissions and submit the repository URL through DLE.

## Reproducibility and privacy

The repository is private. Lecturer access to GitHub must be verified before DLE submission. The original [Lab 03 Transformer archive](Lab-03-Tiny-Transformer/model/lab03_results.zip) and [Lab 04 LoRA archive](Lab-04-Fine-Tune/model/lab04_results.zip) are included in this repository. Both ZIPs match the original supplied files byte-for-byte, as verified by their Git blob hashes and file sizes. Separate Google Drive permissions are no longer required for these archives. Never commit credentials, token caches, private data or generated environments. Preserve original execution results; reproduce into separate output paths. The source and evidence are coursework demonstrations, not production deployments.
