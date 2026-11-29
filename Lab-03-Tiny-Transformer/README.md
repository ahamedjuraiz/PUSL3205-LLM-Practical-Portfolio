# Lab 03 — Developing a Tiny Transformer Language Model

**Status:** Implementation prepared; CPU/GPU execution, evidence and reflection pending.

## 1. Laboratory Session
PUSL3205 — Large Language Models and Generative AI | Lab 03

## 2. Objective
Build a small decoder-only Transformer from scratch, train it for next-character prediction on TinyStories, evaluate validation loss and perplexity, generate text and compare model settings.

## 3. Tasks and Implementation
[Open notebook in Colab](https://colab.research.google.com/github/ahamedjuraiz/PUSL3205-LLM-Practical-Portfolio/blob/main/Lab-03-Tiny-Transformer/notebooks/tiny-transformer.ipynb) | [Source notebook](notebooks/tiny-transformer.ipynb)

The implementation covers all eleven required tasks. It streams a bounded subset of training and validation stories from the official dataset splits, constructs a training-only character vocabulary with UNK/EOS, creates shifted targets, and implements a causal Transformer with learned token and positional embeddings, masked multi-head attention, feed-forward layers, residuals and pre-layer normalization. It includes a causal-mask regression test.

Two randomly initialized models compare 2 versus 3 layers, with 4 attention heads, 3 epochs, AdamW learning rate 0.0003 and seed 42. The notebook automatically selects a profile based on CUDA availability.

| Setting | CPU | GPU |
|---|---:|---:|
| Training stories | 1,000 | 4,000 |
| Validation stories | 200 | 500 |
| Context | 64 | 96 |
| Embedding dimension | 64 | 128 |
| Batch size | 32 | 64 |
| Maximum training blocks | 2,400 | 12,000 |
| Maximum validation blocks | 300 | 1,500 |

Both depths use the same profile and data for a fair within-run comparison. CPU training uses float32; GPU training uses mixed precision. Gradient clipping and dropout are included. Checkpoints are selected by validation loss. The optional Gradio interface is deferred. The smaller CPU profile is a compute-constrained experiment and is not directly comparable to the GPU profile.

Run on a Colab CPU or GPU runtime. The notebook displays actual loss curves, perplexity, parameter counts, timing and samples; it saves checkpoints and verifies their reload. Preserve the downloaded lab03_results.zip before disconnecting. The test is a validation comparison, not an independent test-set estimate.

## 4. Results and Evidence
Pending execution. No measured values or generated stories have been recorded yet.

## 5. Observations

### Environment adaptation
Colab reported that no GPU backend could be assigned. The notebook was adapted to use a reduced CPU profile when CUDA is unavailable, retaining all eleven practical tasks. Actual CPU training results remain pending.

Pending actual results. Compare convergence, model depth, generation quality, and limitations.

## 6. Learning Outcomes
To be reviewed after execution and actual observations.

## References
- [TinyStories dataset](https://huggingface.co/datasets/roneneldan/TinyStories)
- [Eldan & Li (2023), TinyStories](https://arxiv.org/abs/2305.07759)
- [Vaswani et al. (2017), Attention Is All You Need](https://arxiv.org/abs/1706.03762)
