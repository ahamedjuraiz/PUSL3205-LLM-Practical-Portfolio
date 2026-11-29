# Lab 04 — Fine-Tuning an LLM using LoRA/QLoRA

**Status:** Implementation prepared; execution, evidence and reflection pending.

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
Pending actual execution. The notebook will record before/after responses, held-out answer cross-entropy, required-term checks (not semantic accuracy), training loss, adapter metadata, reload result and checksum. Save notebook outputs to GitHub and download the original lab04_results.zip.

## 5. Observations
To be completed from actual outputs. Discuss domain adaptation, memorization, generalization to unseen paraphrases, unsupported answers and compute limitations.

## 6. Learning Outcomes
To be reviewed after execution. Section 11 contains reflection prompts.

## References
- [SmolLM2-360M-Instruct](https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct)
- [PEFT quicktour](https://huggingface.co/docs/peft/quicktour)
- [TRL SFTTrainer](https://huggingface.co/docs/trl/sft_trainer)
- [Hu et al., LoRA](https://arxiv.org/abs/2106.09685)
