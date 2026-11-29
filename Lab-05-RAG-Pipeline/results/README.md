# Results

[Environment check](environment-check.txt) and [baseline smoke test](baseline-smoke-test.json) recorded from student-supplied output. The smoke test returned correct evidence but an incorrect abstention; full comparison pending. Baseline evaluation exports JSON with retrieved evidence, page recall, reciprocal rank and latency, plus a CSV for manual review. Record actual results and later compare to the assigned enhancement.

## Baseline v1 (original local run)
- [Raw evaluation JSON](baseline_evaluation_v1.json) (student-supplied content preserved)
- [Assistant-reviewed CSV](baseline_evaluation_v1_reviewed.csv)
- [Review summary](baseline_evaluation_v1_review_summary.json)

All eight answerable questions falsely abstained; both unknown questions appropriately abstained. Four chunks make top-5 recall trivial. V2 prompt retest must be stored separately; no v2 result yet.
