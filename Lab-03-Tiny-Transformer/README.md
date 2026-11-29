# Lab 03 — Developing a Tiny Transformer Language Model

**Status:** Implementation prepared; GPU execution, evidence and reflection pending.

## 1. Laboratory Session
PUSL3205 — Large Language Models and Generative AI | Lab 03

## 2. Objective
Build a small decoder-only Transformer from scratch, train it for next-character prediction on TinyStories, evaluate validation loss and perplexity, generate text and compare model settings.

## 3. Tasks and Implementation
[Open notebook in Colab](https://colab.research.google.com/github/ahamedjuraiz/PUSL3205-LLM-Practical-Portfolio/blob/main/Lab-03-Tiny-Transformer/notebooks/tiny-transformer.ipynb) | [Source notebook](notebooks/tiny-transformer.ipynb)

The implementation covers all eleven required tasks. It streams 4,000 training and 500 validation stories from the official dataset splits, constructs a training-only character vocabulary with UNK/EOS, creates shifted targets, and implements a causal Transformer with learned token and positional embeddings, masked multi-head attention, feed-forward layers, residuals and pre-layer normalization. It includes a causal-mask regression test.

Two randomly initialized models compare 2 versus 3 layers with 128-dimensional embeddings, 4 heads, context 96, batch 64, 3 epochs, AdamW learning rate 0.0003 and seed 42. The notebook caps training/validation blocks at 12,000/1,500 to bound compute. GPU mixed precision, gradient clipping and dropout are used. Both models use identical subsets, and checkpoints are selected by validation loss. The optional Gradio interface is not included in the initial implementation.

Run on a Colab GPU runtime. The notebook displays actual loss curves, perplexity, parameter counts, timing and samples; it saves checkpoints and verifies their reload. Preserve the downloaded lab03_results.zip before disconnecting. The test is a validation comparison, not an independent test-set estimate.

## 4. Results and Evidence
Pending execution. No measured values or generated stories have been recorded yet.

## 5. Observations
Pending actual results. Compare convergence, model depth, generation quality, and limitations.

## 6. Learning Outcomes
To be reviewed after execution and actual observations.

## References
- [TinyStories dataset](https://huggingface.co/datasets/roneneldan/TinyStories)
- [Eldan & Li (2023), TinyStories](https://arxiv.org/abs/2305.07759)
- [Vaswani et al. (2017), Attention Is All You Need](https://arxiv.org/abs/1706.03762)
