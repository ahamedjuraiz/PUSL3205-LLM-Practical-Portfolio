# Lab 03 — Developing a Tiny Transformer Language Model

**Status:** CPU training and evaluation verified; reflection documented; original model archive preserved and verified.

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
All nine code cells completed without an execution error. The causal mask and checkpoint reload tests passed.

| Configuration | Parameters | Final train loss | Best validation loss | Character perplexity | Training seconds |
|---|---:|---:|---:|---:|---:|
| 2 layers | 114,176 | 2.5345 | 2.4574 | 11.6748 | 30.6820 |
| 3 layers | 164,160 | 2.5329 | 2.4577 | 11.6774 | 40.8885 |

The 2-layer configuration was selected by validation loss. Both models improved across the three epochs. The run used 1,000 training and 200 validation stories, 78 vocabulary IDs, 2,400 training and 300 validation blocks, context 64, and batch 32.

- [Executed notebook](notebooks/tiny-transformer.ipynb)
- [Results and original charts](results/README.md)
- [Checkpoint evidence and configuration](model/README.md)
- [Assessment checklist](assessment-checklist.md)

The Colab runtime saved both configurations and the selected checkpoint; the latter was reloaded and verified in the saved notebook. The original lab03_results.zip was supplied and validated; all eleven files are present and the selected model SHA-256 matches the Colab output exactly. The full archive is preserved in [private Google Drive](https://drive.google.com/file/d/1ibp3xzt-1o4IyK7QYHYx7z9zYNAIr7nm/view?usp=drivesdk); see [model artifacts](model/README.md) for retrieval instructions and checksum. Lecturer access to that private archive must be granted separately if needed.

### Training and validation curves

![Tiny Transformer training and validation loss](results/learning_curves.png)

*Original notebook output from the two model-depth experiments.*

## 5. Observations

### Environment adaptation
Colab reported that no GPU backend could be assigned. The notebook was adapted to use a reduced CPU profile when CUDA is unavailable, retaining all eleven practical tasks. The CPU profile executed successfully (2 threads, PyTorch 2.14.1+cpu, Python 3.13.18).

Both models improved, but the validation losses differ by only 0.0003 at the displayed precision. The baseline used fewer parameters and completed faster. Generated text is largely incoherent, with malformed words and limited narrative continuity. This is evidence of a successful small-scale language modeling experiment, not of a production-quality story generator. The short context, sampled blocks, limited epochs and character tokenization constrain performance. Longer training and contextual or tokenizer experiments are possible improvements; no separate ablation establishes the contribution of any individual mechanism.

## 6. Learning Outcomes
The activity demonstrates causal masking, shifted character targets, Transformer architecture, gradient-based optimization, loss and perplexity evaluation, controlled depth comparison, text sampling and model checkpoint reload. See Section 12 in the notebook for an evidence-based reflection draft to review and personalize.

## References
- [TinyStories dataset](https://huggingface.co/datasets/roneneldan/TinyStories)
- [Eldan & Li (2023), TinyStories](https://arxiv.org/abs/2305.07759)
- [Vaswani et al. (2017), Attention Is All You Need](https://arxiv.org/abs/1706.03762)
