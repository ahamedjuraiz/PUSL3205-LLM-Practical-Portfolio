# Lab 05 — RAG Architecture

**Status:** Core practical complete; comparison, Streamlit upload and dependency snapshot verified; screenshot verified in GitHub; group demonstration pending.

## 1. Laboratory session
PUSL3205 — Large Language Models and Generative AI | Lab 05.

## 2. Objective
Develop a document-grounded university knowledge assistant with local Ollama, LangChain, ChromaDB and Streamlit, support multiple PDFs and user uploads, and evaluate an enhanced retrieval approach against the baseline.

## 3. Tasks and implementation
The baseline uses PyMuPDF page extraction, recursive fixed-size character chunking (900 characters, 150 overlap), Qwen3 Embedding 0.6B, Chroma dense top-5 similarity search and Llama 3.2 3B. Sources include filename, page and chunk ID. The model is prompted to abstain when evidence is insufficient; this behavior is not guaranteed. The UI displays retrieved excerpts, not automatically validated citations. Uploaded documents are indexed in session memory instead of being added to the persistent local corpus. Scanned or encrypted PDFs are not supported. Questions are standalone, not contextual follow-ups.

### Target machine
Windows 11 build 26200; Intel Family 6 Model 142, 4 physical/8 logical CPU cores and 15.6 GiB usable RAM, measured later in Lab 06 on the same reported laptop; Intel UHD 620 student-reported. Generation and cross-encoder ran CPU-first. Exact CPU marketing name, free storage and embedding acceleration were not measured.

### Windows PowerShell setup
From this directory:

```powershell
py -3.12 -m venv rag_env
.\rag_env\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.in
python -c "import chromadb; print('ChromaDB installed successfully')"
python -m pip freeze > requirements.txt
ollama pull llama3.2:3b
ollama pull qwen3-embedding:0.6b
ollama list
python src/check_environment.py
```

Install Python 3.12 and Ollama first if unavailable. Start Ollama if the local service is not running. On macOS/Linux use python3.12 and source rag_env/bin/activate instead. The requirements.in list is the installation specification; requirements.txt is generated from the actual environment as the lab requires.

### Smoke test and evaluation
No authorised university handbook has been supplied. The two generated PDFs are explicitly fictional, with a 10-question test set (8 answerable, 2 unanswerable). This is a repeatable baseline smoke test, not a substitute for the group's academic-document evaluation.

```powershell
python src/create_demo_docs.py
python src/ingest.py --data data/demo
python src/rag_pipeline.py "What prerequisite is required for DS301?"
python src/evaluate.py
python -m streamlit run src/app.py
```

For real authorised documents, put PDFs directly in data/ and run python src/ingest.py. Alternatively upload multiple PDFs in the Streamlit sidebar. Do not commit confidential or copyrighted university documents without permission. Use a matching question/reference dataset for real documents. The demo corpus has only four pages, so top-5 retrieval metrics are not a meaningful stress test of advanced retrieval; use a larger corpus and harder queries for the group comparison.

## 4. Results and evidence
[Environment check transcript](results/environment-check.txt): student-supplied PowerShell output confirms Python 3.12.10, ChromaDB 1.5.9, both Ollama models and 1,024-dimensional embeddings. [Baseline smoke test](results/baseline-smoke-test.json): two PDFs, four chunks; relevant evidence ranked first. Llama returned a false abstention despite explicit evidence. Retrieval 2.2056 s; end-to-end 35.5876 s. Local source revision not yet confirmed (output does not include method field from Group 1 update). Full evaluation subsequently completed below. The generated [requirements.txt](requirements.txt), console evidence, evaluation JSON and reviewed answer table are preserved. The actual upload screenshot was inspected and its original binary verified in GitHub. No metrics or screenshots have been fabricated.

The ten-question [baseline v1 evaluation](results/baseline_evaluation_v1.json) recorded perfect page recall and MRR on the four-chunk corpus, 2.1568 s mean retrieval and 22.7585 s mean total latency. Assistant manual review: 0/8 correct answerable questions; 2/2 appropriate unknown-question abstentions; all eight answerable responses falsely abstained. See [reviewed CSV](results/baseline_evaluation_v1_reviewed.csv). The uploaded CSV originally contained blank grading fields. A stricter score of 0 was assigned to q01 because it states the correct date while denying the answer. The generator may be over-weighting the abstention instruction or fictional labels, but the cause is unconfirmed. V2 uses an evidence-first reading-comprehension prompt shared by all methods; [V2 smoke retests](results/baseline_v2_smoke_tests.json) answered DS301 correctly with S1 and appropriately abstained on the unknown tuition fee. Two selected tests do not establish overall accuracy. The local V1 and V2 generation settings differ, so this is not a prompt-only causal comparison. The Group 1 comparison uses the same v2 generation settings and larger corpus, not v1 metrics as the comparator.

[Group 1 retrieval console summary](results/group1_retrieval_console_summary.json): The retrieval-only Group 1 run completed all 60 retrievals on 24 chunks. Dense: Recall@5 1.0000, MRR 1.0000, mean retrieval 0.218239 s; hybrid: 0.970588, 1.0000, 0.214736 s; rerank: 1.0000, 0.923529, 0.348546 s. Hybrid lost one reference page on g1-10 and reranking recovered it. Dense had ceiling recall and MRR; reranking added approximately 60% latency versus dense and reduced MRR. Small latency differences between dense and hybrid are not evidence of a reliable speed improvement. These are retrieval-only observations, not answer correctness or full-pipeline latency. Original detailed JSON was subsequently supplied and is preserved in the full results.

### Full Group 1 evaluation

| Method | Recall@5 | MRR | Weighted correctness | Abstention | Retrieval (s) | Total (s) |
|---|---:|---:|---:|---:|---:|---:|
| dense | 1.0000 | 1.0000 | 97.06% | 100% | 2.1656 | 16.9418 |
| hybrid | 0.9706 | 1.0000 | 85.29% | 100% | 2.1619 | 18.0540 |
| rerank | 1.0000 | 0.9235 | 97.06% | 100% | 2.2645 | 17.2007 |

All 60 rows in each report were checked, and the original blank-review CSV matched the full JSON. Recall and MRR recomputed from ranked pages, all summary means reproduced within floating-point precision. Both runs returned identical ordered chunk IDs for all 60 pairs. Assistant reviewed correctness using predeclared 0/0.5/1 rubric: dense 16 full, 1 partial; hybrid 13 full, 3 partial, 1 wrong; rerank 16 full, 1 partial. Partial g1-05 across all methods: IT portal correct, physical helpdesk location omitted relative to reference. Hybrid g1-01 wrongly assigns DS102 despite correct rank-1 source, g1-10 correctly gives fee but cannot recover loan period due to missing reference page, g1-17 omits RE-08. Reranking recovers g1-10 but not beyond dense baseline. Rerank drops relevant IT page to rank 5 for g1-05 and DS499 page to rank 2 for g1-08. All nine unknown-question responses correctly abstain. Source-label omissions are tracked separately from factual correctness; no independent human reviewer. Dense baseline preferred for this small synthetic corpus: ties rerank on answer score and recall, has higher MRR, and lowest measured mean total latency. One run per method, no uncertainty estimates; timing differences not proof of reliable speed advantage. Retrieval-only timing is about 0.2–0.35 s vs about 2.2 s interleaved with generation; possible model residency/resource effects, not measured. No general superiority claim.

[Full raw results](results/group1_comparison.json) · [Reviewed responses](results/group1_comparison_review.csv) · [Verification](results/group1_verification.md)

### Streamlit application tests

Four student-supplied Streamlit text transcripts confirm all three retrieval methods and a two-document answer. For the library question, dense and rerank recover both required pages and answer correctly; hybrid recovers only the fee page, correctly reports LKR 20 per book per day and declines the missing 14-day loan period. Single-request UI timings (retrieval/total seconds): dense 6.16/35.05; hybrid 2.20/25.80; rerank 2.40/25.93. The DS499/DS301 rerank question correctly gives 30 credits and DS201 Statistical Learning with both supporting pages retrieved (2.71/32.87 s), but does not explicitly cite source labels. The subsequent screenshot confirms upload indexing mode (two PDFs, 12 chunks). These UI timings are not added to the controlled benchmark. Original screenshot binary verified in GitHub.

[Actual UI text evidence](results/streamlit_test_evidence.md) · [Structured UI test results](results/streamlit_test_results.json)

### Final evidence verification

The uploaded Windows Python 3.12.10 pip freeze contains 144 pinned packages, all direct requirements.in packages present. Original file UTF-16 LE with BOM, normalized to UTF-8/LF without changing package pins in requirements.txt. Original SHA-256: 0479cc12d68c9b0a44663386042053e1e2c4a79652ea8c1435e33a87f2ceeaa3. Freeze matches previously reported versions and includes rank-bm25 0.2.2, sentence-transformers 6.3.0, torch 2.15.0 and transformers 5.24.1. This is an observed Windows environment snapshot, not a verified fresh-environment installation.

Student-supplied screenshot confirms Upload PDFs selected, C — Hybrid + cross-encoder, top-k 5, academic_handbook.pdf and programme_catalogue.pdf, and 12 indexed chunks. It displays the correct 30-credit DS499 and DS201 Statistical Learning prerequisite answer, with 2.71 s retrieval and 32.87 s total, matching the fourth UI transcript. Source excerpts are collapsed in the screenshot; the supplied text transcript records the supporting pages. The actual screenshot was inspected and the GitHub blob SHA-1 matches the original uploaded PNG. No group live demonstration is claimed.

[Verification record](results/final-evidence-verification.md) · [Actual screenshot](screenshots/multiple-pdf-upload.png)

### Visual evidence: multiple-PDF upload

![Streamlit multiple-PDF RAG test](screenshots/multiple-pdf-upload.png)

*Existing execution screenshot showing two uploaded PDFs and the answer generated using the reranking method.*

## 5. Observations
The first smoke test distinguishes correct retrieval from failed generation: DS201 was explicitly stated in S1, but the model falsely abstained. The evidence-first prompt improved the selected smoke cases, not a controlled prompt-only comparison. In the full paired study, dense retrieval was the best choice for this small corpus: it matched reranking's recall and weighted correctness while attaining higher MRR and lower measured mean total latency. Hybrid missed a second required page for g1-10; reranking recovered it, demonstrating a local benefit over fusion alone, not a general improvement over dense. Reranking also reduced the number of answerable responses without source labels from 3 to 1, but source-label presence is not citation validity. The small synthetic corpus, one run per method and assistant judging limit generalization. The large individual UI latency spike is not evidence of typical latency.

## 6. Learning outcomes
Practical learning outcomes demonstrated by the recorded work: local PDF ingestion and vector indexing; distinction between retrieval failure and generation failure; use of BM25, reciprocal rank fusion and cross-encoder reranking; evidence-grounded answering and abstention; controlled comparison of relevance, answer correctness and latency; and operation of the Streamlit interface. Student reflection/review still required.

## Advanced group activity
[Group 1 — Hybrid Retrieval and Reranking](advanced-rag/README.md). Compare A dense, B BM25 + dense + RRF, C hybrid + MiniLM reranking. Use four generated fictional PDFs (24 pages) and 20 questions, including 17 answerable and 3 unknown. Run the Group 1 instructions after baseline smoke test. Actual comparative results above; group demonstration not confirmed.


### Reproduction without overwriting evidence

Use the commands in [advanced RAG setup](advanced-rag/README.md) with new output paths. Post-experiment reproducibility fix (30 November 2026): the originally evaluated index has a byte-derived signature. Regenerating identical PDFs can change PDF identifiers and therefore the signature. [Verifier](src/verify_group1_index.py) compares every source/page/chunk text and the chunking/embedding configuration against the 24 unique historical chunks preserved in group1_comparison.json; it rejects mismatches. The content check passed five offline checks using the original report and simulated index records (valid regenerated IDs, altered text, missing record, wrong page, wrong embedding). No new Chroma/Windows/Ollama end-to-end execution was performed. This verifies logical contents, not exact embedding vectors or reproduced rankings.

## References
- PUSL3205 Lab Sheet 5.
- https://ollama.com/library/llama3.2
- https://ollama.com/library/qwen3-embedding
- https://docs.langchain.com/oss/python/integrations/embeddings
- https://reference.langchain.com/python/langchain-chroma/vectorstores/Chroma/similarity_search

### Additional screenshot evidence

All seven student screenshots are present in GitHub. See the [evidence index](screenshots/README.md). The new reranking UI test took 55.20 s retrieval and 79.98 s total; cause unverified. These individual timings are not combined with the controlled benchmark.
