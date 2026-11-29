# Verification

All 60 rows in each report were checked, and the original blank-review CSV matched the full JSON. Recall and MRR recomputed from ranked pages, all summary means reproduced within floating-point precision. Both runs returned identical ordered chunk IDs for all 60 pairs. Assistant reviewed correctness using predeclared 0/0.5/1 rubric: dense 16 full, 1 partial; hybrid 13 full, 3 partial, 1 wrong; rerank 16 full, 1 partial. Partial g1-05 across all methods: IT portal correct, physical helpdesk location omitted relative to reference. Hybrid g1-01 wrongly assigns DS102 despite correct rank-1 source, g1-10 correctly gives fee but cannot recover loan period due to missing reference page, g1-17 omits RE-08. Reranking recovers g1-10 but not beyond dense baseline. Rerank drops relevant IT page to rank 5 for g1-05 and DS499 page to rank 2 for g1-08. All nine unknown-question responses correctly abstain. Source-label omissions are tracked separately from factual correctness; no independent human reviewer. Dense baseline preferred for this small synthetic corpus: ties rerank on answer score and recall, has higher MRR, and lowest measured mean total latency. One run per method, no uncertainty estimates; timing differences not proof of reliable speed advantage. Retrieval-only timing is about 0.2–0.35 s vs about 2.2 s interleaved with generation; possible model residency/resource effects, not measured. No general superiority claim.

Original uploaded byte hashes (local verification; GitHub copies preserve parsed contents, not guaranteed original newline/BOM bytes):

- group1_comparison.json: 692938f9dce98c8c5c5d7aa76f49f13a2947e749511094c8d895ba6b4b7b071d
- group1_retrieval_smoke.json: d06021ba6108f3350fdf8599bdef881c93f083fab32e5483a0c09f50cc00795c
- group1_comparison_review.csv (unscored original): 0c762a358f4db575f09886b0206805dc2f25109ca6bc2ddbd6358f599d1be8ce

Unscored CSV reconstructed from verified matching original rows; reviewed CSV is assistant-scored, not claimed as student or independent human review.

| Method | Recall@5 | MRR | Weighted correctness | Abstention | Retrieval (s) | Total (s) |
|---|---:|---:|---:|---:|---:|---:|
| dense | 1.0000 | 1.0000 | 97.06% | 100% | 2.1656 | 16.9418 |
| hybrid | 0.9706 | 1.0000 | 85.29% | 100% | 2.1619 | 18.0540 |
| rerank | 1.0000 | 0.9235 | 97.06% | 100% | 2.2645 | 17.2007 |
