# Results

[Environment check](environment-check.txt) and [baseline smoke test](baseline-smoke-test.json) recorded from student-supplied output. The smoke test returned correct evidence but an incorrect abstention; full comparison pending. Baseline evaluation exports JSON with retrieved evidence, page recall, reciprocal rank and latency, plus a CSV for manual review. Record actual results and later compare to the assigned enhancement.

## Baseline v1 (original local run)
- [Raw evaluation JSON](baseline_evaluation_v1.json) (student-supplied content preserved)
- [Assistant-reviewed CSV](baseline_evaluation_v1_reviewed.csv)
- [Review summary](baseline_evaluation_v1_review_summary.json)

All eight answerable questions falsely abstained; both unknown questions appropriately abstained. Four chunks make top-5 recall trivial. [V2 smoke tests](baseline_v2_smoke_tests.json) stored separately: one correct grounded response, one correct abstention. Full comparison pending.

## Group 1 retrieval-only experiment
[Console-derived summary](group1_retrieval_console_summary.json). The retrieval-only Group 1 run completed all 60 retrievals on 24 chunks. Dense: Recall@5 1.0000, MRR 1.0000, mean retrieval 0.218239 s; hybrid: 0.970588, 1.0000, 0.214736 s; rerank: 1.0000, 0.923529, 0.348546 s. Hybrid lost one reference page on g1-10 and reranking recovered it. Dense had ceiling recall and MRR; reranking added approximately 60% latency versus dense and reduced MRR. Small latency differences between dense and hybrid are not evidence of a reliable speed improvement. These are retrieval-only observations, not answer correctness or full-pipeline latency. Original detailed JSON remains pending; results are transcribed from student console output.
