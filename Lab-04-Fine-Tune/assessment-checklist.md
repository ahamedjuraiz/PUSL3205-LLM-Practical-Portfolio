# Lab 04 task verification

| Lab sheet task | Evidence | Status |
|---|---|---|
| 1. Install libraries | All six installed; versions recorded, unrelated dependency conflicts noted | Verified |
| 2. GPU check | Tesla T4, 14.56 GiB, explanation | Verified |
| 3. Model selection | SmolLM2-360M-Instruct, revision recorded | Verified |
| 4. Dataset | 36 training pairs, 18 evaluation questions | Verified |
| 5. PEFT LoRA | 1,638,400 trainable parameters, rank 16 | Verified |
| 6. Supervised fine-tuning | Six epochs, completion-only loss | Verified |
| 7–8. Before/after tests | All 18 identical questions, including 15 unseen questions | Verified |

QLoRA is conditional, not required. Adapter saved, reloaded and archive preserved. Reflection draft completed. Poor generalization and unknown-policy hallucinations are documented; no grade is guaranteed.

Supplementary [semantic review](results/semantic-review.md) distinguishes factual correctness from keyword matching without retraining or modifying original outputs.
