# Group 1 — Hybrid Retrieval and Reranking

Assignment confirmed by student. Group member names and actual group discussion/demo are not confirmed.

## Method
A: dense vector top-5. B: dense and BM25 each retrieve up to 15 candidates, RRF (constant 60), then top-5. C: rerank up to 20 fused candidates using CPU cross-encoder/ms-marco-MiniLM-L2-v2, then top-5. Same chunks, generation model, temperature, seed and prompt. See [architecture source](architecture.mmd) and [code](../src/hybrid.py).

```mermaid
flowchart TD
    A[PDF corpus] --> B[Extract and chunk pages]
    B --> C[Qwen3 embeddings + Chroma]
    B --> D[BM25 lexical index]
    Q[Question] --> E[Dense retrieval]
    Q --> F[BM25 retrieval]
    C --> E
    D --> F
    E --> G[Reciprocal rank fusion]
    F --> G
    E --> H[Baseline top 5]
    G --> I[Hybrid top 5]
    G --> J[MiniLM cross encoder reranking]
    J --> K[Reranked top 5]
    H --> L[Same Llama 3.2 3B prompt]
    I --> L
    K --> L
    L --> M[Answer and retrieved evidence]
```

The reranker scores question/chunk pairs; scores are not calibrated probabilities or proof of answer correctness. Model download occurs on first use. RRF combines ranks without comparing raw BM25 and vector distances.

## Corpus and evaluation
[Corpus source](corpus.json): four fictional university documents with 24 pages and distractor topics; generated PDFs are clearly marked fictional. [20 questions](../evaluation/group1_questions.json): 17 answerable (including multi-source and exact-code questions) and 3 unknown. This controlled synthetic experiment is not an evaluation on actual university policies. Substitute approved university documents and matching references if required by lecturer.

From Lab 05 directory in active rag_env:
```powershell
python src/create_group1_docs.py
python src/ingest.py --data data/group1
python src/compare_group1.py --output results/reproduced/group1_comparison.json
python -m streamlit run src/app.py
```
Optional retrieval-only smoke test: python src/compare_group1.py --retrieval-only --output results/reproduced/group1_retrieval_smoke.json. A full run is required for answer correctness. Full run produces 60 answers (20 × 3). Warm-up is excluded, setup times recorded, method order randomized with seed 42. Recall@5 is the fraction of reference pages recovered within five chunks; MRR is first relevant chunk rank reciprocal. Unknown questions are excluded from retrieval metrics. Compare mean retrieval and end-to-end latency, which are hardware-specific. Historical results are available in the [verified comparison](../results/README.md); new runs must use separate output paths.

## Manual review
For a new run open results/reproduced/group1_comparison_review.csv. The historical reviewed CSV contains assistant scores, not an independent human review. For answerable questions score 1 for all required facts correct without unsupported material, 0.5 for partially correct without major contradiction, 0 for wrong, unsupported or missing answer. For unknown questions score abstention_correct=1 only if the answer appropriately admits insufficient evidence without inventing facts; otherwise 0. Leave nonapplicable cells empty. Add notes. Run `python src/score_review.py --report results/reproduced/group1_comparison.json --review results/reproduced/group1_comparison_review.csv --output results/reproduced/group1_manual_scores.json`. The updated aggregation CLI accepts separate paths; original evidence is retained. Prefer a blinded independent reviewer and record reviewer process; no reviewer is assumed.

## Deliverables
Working app, setup, architecture, evaluation corpus, actual local experiments, assistant-reviewed answers, technical report findings, upload test and dependency snapshot verified. Screenshot binary verified in GitHub; actual group demonstration remains pending. Student review of scores and reflection required. See [technical report](technical-report.md).

## References
- PUSL3205 Lab Sheet 5, Group 1.
- https://huggingface.co/cross-encoder/ms-marco-MiniLM-L2-v2
- https://sbert.net/docs/cross_encoder/usage/usage.html
