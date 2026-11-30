# Model artifacts

The original Colab archive has been supplied, independently inspected and preserved in the author's personal Google Drive (Colab Notebooks folder).

**[Download lab03_results.zip (restricted Google Drive access)](https://drive.google.com/file/d/1ibp3xzt-1o4IyK7QYHYx7z9zYNAIr7nm/view?usp=drivesdk)**

- Archive size: 1,597,658 bytes
- Archive SHA-256: fef15f0e6a48fd74840354f11010c1e6a24517ae18abd93e868173fbc712b786
- ZIP integrity check: passed; all 11 expected files present.
- Selected model: baseline_2_layers
- Selected model size: 468,202 bytes
- Selected model SHA-256: cd47f3f2be51592c10569e8a715e59cbc2d77be01824a2f3108d300227d534ac
- Selected checkpoint checksum exactly matches the saved Colab execution.
- Three-layer model SHA-256: 37f75a686f0aaff73d866059b3c744d175c6c0bdd336da865815fbda26f7c515

The Drive upload was verified by file metadata (name, size and restricted sharing). The lecturer will require separate Drive permission if they need the weights. The model binaries are stored outside Git, as planned, rather than duplicated here.

## Reuse
Download and extract the archive, open the [executed notebook](../notebooks/tiny-transformer.ipynb), and use its TinyTransformer architecture with config.json, vocabulary.json and selected_model.pt. The saved notebook demonstrates checkpoint reload and matching logits. Load trusted checkpoints with weights_only=True. The binary itself was not independently executed again outside Colab.

[Configuration](config.json) | [Vocabulary](vocabulary.json) | [Experiment metadata](experiment_metadata.json) | [Full archive checksums](SHA256SUMS.txt)

Audit recheck, 30 November 2026: local supplied original archive again passed CRC and recorded SHA-256; Drive metadata confirms 1,597,658 bytes and owner-only permissions. The containing folder holds the two model ZIPs; lecturer Viewer access is still required. Remote ZIP bytes were not independently rehashed.
