# Final reflection — PUSL3205 practical portfolio

**Evidence-based draft for student review and personalization.** This draft summarizes the actual recorded laboratory work. It does not assert unrecorded individual contributions, group demonstration attendance or personal experiences. Review the wording and replace or expand it with your own genuine reflections before submission.

## Progression across the six laboratories

The practical work progressed from conventional text classification to Transformer language modeling, parameter-efficient adaptation, retrieval-augmented generation and tool-using agents. The central theme is that a useful AI system needs controlled data, reproducible evaluation and verification of its outputs, rather than simply a plausible model response.

### Lab 01 — Traditional NLP and machine learning

The comparison of Bag-of-Words and TF-IDF with Logistic Regression and Linear SVM demonstrated how preprocessing and representation affect sentiment classification. Selecting the model using training cross-validation avoided selecting on the held-out test set. The selected TF-IDF SVM achieved 86.20% accuracy and 86.15% positive-class F1 on 594 test sentences, but failed on examples involving sarcasm and negation. The initial parsing error and its correction reinforced the need to validate dataset structure and class counts before training.

### Lab 02 — AI in everyday challenges

EcoReward translated the problem of disposable plastic into a product concept with a student-ID scan, verified action, transparent points rules and a visual mock-up. A useful design distinction was to keep the reward calculation deterministic while using an LLM for explanations and personalized tips. The concept would still require verification, data protection, reward funding and user testing before deployment. The original development prompt history is unavailable; a later LLM-assisted design review is explicitly separated from the group presentation.

### Lab 03 — Tiny Transformer

Building the causal language model from scratch demonstrated token and positional embeddings, masked attention, residuals, normalization and next-token prediction. The reduced CPU profile made the experiment possible when a Colab GPU was unavailable. The two-layer model reached validation character perplexity 11.6748, compared with 11.6774 for three layers, and was faster. The near-identical loss does not establish a general advantage of shallower models. The incoherent generated stories show that improved prediction loss alone does not establish useful generation quality. Saving configuration, vocabulary and checkpoints was important for reuse.

### Lab 04 — LoRA adaptation

The small instruction-tuned model was adapted to a fictional computer-shop dataset with approximately 0.45% of parameters trainable. The LoRA adapter reduced training loss from 2.320847 to 0.148636, but the before/after answers revealed wrong prices and unsupported facts. The supplementary semantic review scored 2/15 versus 9/15 answerable questions, while unknown-question abstention fell from 1/3 to 0/3. These results show the difference between learning domain patterns and knowing when information is unavailable. The dataset is small, and the review is assistant-generated rather than an independent human evaluation.

### Lab 05 — Retrieval-augmented generation

The initial dense retrieval experiment returned relevant passages but generated false abstentions. This separated retrieval quality from answer generation. The larger 24-chunk synthetic corpus supported a controlled comparison of dense retrieval, BM25 with reciprocal rank fusion, and cross-encoder reranking. Dense and reranked retrieval both achieved weighted answer correctness of 97.06%, but dense had higher MRR and lower observed mean total latency. Hybrid missed a required page on one multi-source question, which reranking recovered. Additional complexity therefore needs evidence of benefit rather than being assumed to improve accuracy. The small fictional corpus and non-independent answer review limit generalization to real university documents.

### Lab 06 — AI agents (Parts A–D)

The tool-using agent extended language generation to actual Windows Calculator operations, local tools, SQLite memory, RAG and Google Calendar. The first Calculator test showed a mismatch between the independently calculated value and the real GUI display; verifying the display made the successful retest more meaningful. The memory agent's unintended arithmetic calls demonstrated why explicit intent gating is necessary. The RAG agent recovered from invalid model arguments through a logged read-only fallback, whereas Calendar event creation required validated arguments and explicit user confirmation. The successful API response and Calendar UI showed the real event at the requested local time. These examples reinforce that model intent, tool execution and verified outcomes are separate stages.

## Limitations and future improvements

The experiments used small datasets and limited hardware, with single-run results rather than repeated statistical estimates. Some answers were judged by an assistant and require student review. The synthetic RAG corpus should not be mistaken for actual university policy. More rigorous work would include independent answer review, stronger out-of-distribution tests, additional approved university documents, and explicit security/permission checks. In an agent, the priority is reliable tool routing, bounded actions, data protection and verification before expanding autonomy.

## Conclusion

The recorded work demonstrates the practical progression from preprocessing and evaluation to model construction, adaptation, grounding and controlled actions. The strongest evidence is the combination of original execution outputs, preserved failures, reproducible source code and documented limitations. The final submission should retain this evidence and avoid overstating what was tested.

**Student review before submission:** personalize this draft with your actual learning, your own role in the group work if appropriate, and your own conclusions. Lab 06 scope A–D was confirmed by the student on 30 November 2026. Further Lab 05 improvements were declined; the group demonstration remains unconfirmed and is not claimed.
