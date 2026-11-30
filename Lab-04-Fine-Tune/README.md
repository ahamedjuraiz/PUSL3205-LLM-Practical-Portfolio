# Lab 04 — Fine-Tuning an LLM using LoRA/QLoRA

**Status:** GPU fine-tuning and evaluation verified; reflection and original adapter archive preserved.

## 1. Laboratory Session
PUSL3205 — Large Language Models and Generative AI | Lab 04

## 2. Objective
Adapt an instruction-tuned causal language model to a small domain dataset using parameter-efficient supervised fine-tuning and compare base and adapted models on identical questions, including unseen questions.

## 3. Tasks and Implementation
[Open in Colab](https://colab.research.google.com/github/ahamedjuraiz/PUSL3205-LLM-Practical-Portfolio/blob/main/Lab-04-Fine-Tune/notebooks/lora-fine-tuning.ipynb) | [Notebook](notebooks/lora-fine-tuning.ipynb)

The notebook installs the six specified libraries, checks actual hardware and records package versions, uses HuggingFaceTB/SmolLM2-360M-Instruct, and creates a synthetic computer-shop domain called TechPoint. The [dataset](dataset/README.md) has 36 training Q&A pairs across 12 policies and 18 comparison questions (12 unseen paraphrases, 3 unseen unknown-policy questions and 3 seen diagnostics). No real shop policies are asserted.

LoRA is configured with rank 16, alpha 32, dropout 0.05 and q_proj/v_proj targets. The base weights are frozen and actual trainable parameters are counted. The notebook implements completion-only supervised cross-entropy through an explicit PyTorch loop using Hugging Face Transformers and PEFT, a supported alternative to TRL SFTTrainer. All six requested packages are installed, but TRL and bitsandbytes are not used by this LoRA workflow. The lab permits LoRA; 4-bit QLoRA is not necessary for this smaller model on a suitable GPU.

The GPU profile trains for 6 epochs with autocast; CPU fallback trains for 4 epochs in float32. Both use batch size 4, AdamW learning rate 0.0005, seed 42 and fixed greedy generation (64 new tokens). No evaluation-based tuning is performed. The lab's duplicated tasks 7 and 8 are addressed by the same comparison.

## 4. Results and Evidence
All nine code cells executed. Tesla T4 (14.56 GiB), six epochs, 14.1897 seconds training. 1,638,400 of 363,459,520 parameters trained (0.4508%). Training loss fell from 2.320847 to 0.148636.

| Metric | Base | LoRA |
|---|---:|---:|
| Seen required-term checks | 1/3 | 3/3 |
| Unseen paraphrase checks | 1/12 | 5/12 |
| Combined checks | 2/15 | 8/15 |
| Held-out answer loss | 2.913784 | 0.417082 |
| Appropriate uncertainty on unknown questions (manual review) | 1/3 | 0/3 |

The exact response reload check passed. The adapter checksum independently matches the original Colab output. See [results](results/README.md), [model archive and checksums](model/README.md), [visual evidence](screenshots/README.md) and [assessment checklist](assessment-checklist.md). The [original ZIP](model/lab04_results.zip) is included in GitHub and matches the original supplied archive by Git blob hash and exact size.

### Training loss curve

![LoRA training loss](results/training_loss.png)

*Original notebook output from the six-epoch fine-tuning run.*

### Supplementary semantic assessment

A retrospective assistant semantic review of the 18 saved responses (not a new model run, not independent human grading) addresses the required-term metric's false positives and negatives. Strict binary question-level scoring gives base 0/3 vs LoRA 3/3 on seen questions, 2/12 vs 6/12 on unseen paraphrases, and 2/15 vs 9/15 across answerable questions. Unknown-question abstention remains 1/3 vs 0/3. The original keyword results remain unchanged. Warranty duration and pickup advice are judged against the question's requested facts; the baseline seen payment answer is rejected because it explicitly denies cash. The sample is small and review is non-blinded; student review required.

[Review rubric, per-question reasoning and results](results/semantic-review.md).

## 5. Observations
LoRA improved training and reference-answer loss and several policy answers, but the unseen return period and several service prices were incorrect. Unknown-policy hallucinations remained and appropriate uncertainty worsened. Substring checks have both false positives (baseline cash denial) and false negatives (warranty duration and pickup advice). The pip installation reported conflicts with unrelated preinstalled Gradio/Diffusers packages, but the required workflow executed. See Section 11 for detailed examples, limitations and proposed improvements.

## 6. Learning Outcomes
The activity demonstrates PEFT, completion-only supervised training, reproducible comparisons, critical response evaluation, uncertainty limitations and adapter persistence. Section 11 contains the evidence-based reflection for student review.

## References
- [SmolLM2-360M-Instruct](https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct)
- [PEFT quicktour](https://huggingface.co/docs/peft/quicktour)
- [TRL SFTTrainer](https://huggingface.co/docs/trl/sft_trainer)
- [Hu et al., LoRA](https://arxiv.org/abs/2106.09685)
