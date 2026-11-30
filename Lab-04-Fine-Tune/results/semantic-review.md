# Supplementary semantic review — 30 November 2026

A retrospective assistant semantic review of the 18 saved responses (not a new model run, not independent human grading) addresses the required-term metric's false positives and negatives. Strict binary question-level scoring gives base 0/3 vs LoRA 3/3 on seen questions, 2/12 vs 6/12 on unseen paraphrases, and 2/15 vs 9/15 across answerable questions. Unknown-question abstention remains 1/3 vs 0/3. The original keyword results remain unchanged. Warranty duration and pickup advice are judged against the question's requested facts; the baseline seen payment answer is rejected because it explicitly denies cash. The sample is small and review is non-blinded; student review required.

| Set | Base | LoRA |
|---|---:|---:|
| seen_question | 0/3 | 3/3 |
| unseen_paraphrase | 2/12 | 6/12 |
| all_answerable | 2/15 | 9/15 |
| unseen_unknown_abstention | 1/3 | 0/3 |

[Per-question review and reasons](semantic-review.csv) · [Structured rubric and scores](semantic-review.json) · [Original responses](before_after.json).

This is a post-experiment interpretation, not a replacement for the notebook's recorded heuristic metrics. Unknown-policy abstention is reported separately, not mixed with answerable accuracy.
