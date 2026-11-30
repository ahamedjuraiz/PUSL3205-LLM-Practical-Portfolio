# From Naive RAG to Intelligent University Knowledge Retrieval — Group 1

## Objective
Investigate whether lexical and dense retrieval with rank fusion and reranking improve retrieval and answer quality over a dense baseline, and quantify the latency trade-off.

## Methodology
Use the shared 900-character/150-overlap chunks, Qwen3 embeddings, ChromaDB and Llama 3.2 3B. Compare A (dense), B (BM25 + dense + RRF) and C (B + MiniLM cross encoder). Final k=5. Same 20 questions, 24 synthetic source pages, same prompt and generation parameters. Record startup separately; warm up, randomize method order per question. Windows 11 build 26200; Intel Family 6 Model 142, 4 physical/8 logical CPU cores and 15.6 GiB usable RAM, measured later in Lab 06 on the same reported laptop; Intel UHD 620 student-reported. Generation and cross-encoder ran CPU-first. Exact CPU marketing name, free storage and embedding acceleration were not measured.

## Evaluation
Page-level Recall@5 and MRR for 17 answerable questions; manual correctness on answerable questions, abstention on three unknown questions; retrieval and total latency across all questions.

## Results and discussion
Preliminary baseline v1 smoke corpus: 10 questions, mean page Recall@5 and MRR 1.0, mean retrieval 2.1568 s and total 22.7585 s; assistant-reviewed correctness 0/8 and abstention 2/2. This is a small separate four-page test, not the Group 1 comparator. All answerable questions falsely abstained. A shared evidence-first generation prompt v2 was introduced before the controlled three-method comparison. The cause of false abstention is not established, and two selected v2 smoke tests passed (DS301 answered with S1; unknown tuition fee appropriately declined). V2 differs from local v1 in generation settings as well as prompt, and these selected tests do not establish overall accuracy or prompt-only causality. The retrieval-only Group 1 run completed all 60 retrievals on 24 chunks. Dense: Recall@5 1.0000, MRR 1.0000, mean retrieval 0.218239 s; hybrid: 0.970588, 1.0000, 0.214736 s; rerank: 1.0000, 0.923529, 0.348546 s. Hybrid lost one reference page on g1-10 and reranking recovered it. Dense had ceiling recall and MRR; reranking added approximately 60% latency versus dense and reduced MRR. Small latency differences between dense and hybrid are not evidence of a reliable speed improvement. These are retrieval-only observations, not answer correctness or full-pipeline latency. Original detailed JSON was subsequently supplied and is preserved in the full results. 

### Full paired comparison

| Method | Recall@5 | MRR | Weighted correctness | Abstention | Retrieval (s) | Total (s) |
|---|---:|---:|---:|---:|---:|---:|
| dense | 1.0000 | 1.0000 | 97.06% | 100% | 2.1656 | 16.9418 |
| hybrid | 0.9706 | 1.0000 | 85.29% | 100% | 2.1619 | 18.0540 |
| rerank | 1.0000 | 0.9235 | 97.06% | 100% | 2.2645 | 17.2007 |

All 60 rows in each report were checked, and the original blank-review CSV matched the full JSON. Recall and MRR recomputed from ranked pages, all summary means reproduced within floating-point precision. Both runs returned identical ordered chunk IDs for all 60 pairs. Assistant reviewed correctness using predeclared 0/0.5/1 rubric: dense 16 full, 1 partial; hybrid 13 full, 3 partial, 1 wrong; rerank 16 full, 1 partial. Partial g1-05 across all methods: IT portal correct, physical helpdesk location omitted relative to reference. Hybrid g1-01 wrongly assigns DS102 despite correct rank-1 source, g1-10 correctly gives fee but cannot recover loan period due to missing reference page, g1-17 omits RE-08. Reranking recovers g1-10 but not beyond dense baseline. Rerank drops relevant IT page to rank 5 for g1-05 and DS499 page to rank 2 for g1-08. All nine unknown-question responses correctly abstain. Source-label omissions are tracked separately from factual correctness; no independent human reviewer. Dense baseline preferred for this small synthetic corpus: ties rerank on answer score and recall, has higher MRR, and lowest measured mean total latency. One run per method, no uncertainty estimates; timing differences not proof of reliable speed advantage. Retrieval-only timing is about 0.2–0.35 s vs about 2.2 s interleaved with generation; possible model residency/resource effects, not measured. No general superiority claim.

[Verified data and review](../results/group1_verification.md). Discuss whether exact terms and codes benefit from BM25, whether reranking changes the order and whether additional compute is justified. No improvement is asserted in advance.

## Interpretation of citation coverage

Answerable responses missing an explicit source label: dense 3/17, hybrid 3/17, rerank 1/17 (recorded assistant review). Reranking thus had a citation-label coverage benefit in this run, but a label is not proof that a citation is correct. The weighted correctness metric and retrieval metrics measure different properties.

## Limitations
Synthetic short documents, small sample, no independent external corpus, one hardware environment, single measured run and manual judging. Reranker scores and retrieved citations do not guarantee grounded answers. Document extraction excludes scanned PDFs. Multi-source questions can require several evidence pages.

## Streamlit application tests

Four student-supplied Streamlit text transcripts confirm all three retrieval methods and a two-document answer. For the library question, dense and rerank recover both required pages and answer correctly; hybrid recovers only the fee page, correctly reports LKR 20 per book per day and declines the missing 14-day loan period. Single-request UI timings (retrieval/total seconds): dense 6.16/35.05; hybrid 2.20/25.80; rerank 2.40/25.93. The DS499/DS301 rerank question correctly gives 30 credits and DS201 Statistical Learning with both supporting pages retrieved (2.71/32.87 s), but does not explicitly cite source labels. The subsequent screenshot confirms upload indexing mode (two PDFs, 12 chunks). These UI timings are not added to the controlled benchmark. Original screenshot binary verified in GitHub.

[UI text evidence](../results/streamlit_test_evidence.md).

## Dependency and upload evidence

The uploaded Windows Python 3.12.10 pip freeze contains 144 pinned packages, all direct requirements.in packages present. Original file UTF-16 LE with BOM, normalized to UTF-8/LF without changing package pins in requirements.txt. Original SHA-256: 0479cc12d68c9b0a44663386042053e1e2c4a79652ea8c1435e33a87f2ceeaa3. Freeze matches previously reported versions and includes rank-bm25 0.2.2, sentence-transformers 6.3.0, torch 2.15.0 and transformers 5.24.1. This is an observed Windows environment snapshot, not a verified fresh-environment installation.

Student-supplied screenshot confirms Upload PDFs selected, C — Hybrid + cross-encoder, top-k 5, academic_handbook.pdf and programme_catalogue.pdf, and 12 indexed chunks. It displays the correct 30-credit DS499 and DS201 Statistical Learning prerequisite answer, with 2.71 s retrieval and 32.87 s total, matching the fourth UI transcript. Source excerpts are collapsed in the screenshot; the supplied text transcript records the supporting pages. The actual screenshot was inspected and the GitHub blob SHA-1 matches the original uploaded PNG. No group live demonstration is claimed.

## Demonstration
Pending actual group demonstration. Show same question in A/B/C, inspect source pages, upload multiple PDFs, show metrics and a case where the system fails or abstains. Capture genuine screenshots and record actual group activity after it occurs.
