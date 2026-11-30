# Evaluation

`demo_questions.json` contains ten questions with reference answers and supporting source pages for the fictional smoke-test corpus. Eight are answerable, two are unanswerable. Run the baseline evaluation on the matching index, then review correctness and abstention manually. Recall@5 is page-level recall, MRR is based on first relevant retrieved chunk; no metric is claimed before execution. Four pages are insufficient for rigorous retrieval comparison. Use a larger authorised university corpus for the assigned group study.

Group 1 corpus: [20 questions](group1_questions.json), 17 answerable and 3 unknown. Historical raw results and review are in [results](../results/README.md). Reproduce into a new directory using the [Group 1 setup](../advanced-rag/README.md) so original evidence is not overwritten.
