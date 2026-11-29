# TechPoint synthetic domain dataset

TechPoint is a fictional computer shop. All prices, opening hours and policies are synthetic coursework examples and must not be represented as real business information.

- train.jsonl: 36 Q&A pairs, 12 facts × 3 phrasings.
- evaluation.jsonl: 12 unseen paraphrases, 3 unknown-policy questions and 3 seen-question diagnostics.

Unseen paraphrases test different wording of facts taught during training, not unseen facts. The unknown questions probe unsupported claims; their answers are not included in training. Evaluation examples include expected answers and simple keyword groups for diagnostic checks only. No evaluation answer is supplied to generation. The notebook embeds identical records for self-contained execution.

The dataset is assistant-authored for this coursework and should be reviewed by the student.
