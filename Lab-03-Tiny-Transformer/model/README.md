# Model artifacts

The original Colab archive has been supplied, independently inspected and preserved in this repository. A private Google Drive backup is also retained.

**[Download lab03_results.zip from GitHub](lab03_results.zip)**

- Archive size: 1,597,658 bytes
- Archive SHA-256: fef15f0e6a48fd74840354f11010c1e6a24517ae18abd93e868173fbc712b786
- ZIP integrity check: passed; all 11 expected files present.
- Selected model: baseline_2_layers
- Selected model size: 468,202 bytes
- Selected model SHA-256: cd47f3f2be51592c10569e8a715e59cbc2d77be01824a2f3108d300227d534ac
- Selected checkpoint checksum exactly matches the saved Colab execution.
- Three-layer model SHA-256: 37f75a686f0aaff73d866059b3c744d175c6c0bdd336da865815fbda26f7c515

The GitHub archive matches the original supplied ZIP by file size and Git blob SHA-1 (`ea2a1329b9b39dffd2a4f2986863cd1262ad392d`). The original ZIP passed the CRC integrity test and the SHA-256 check above. The model binaries are contained within the ZIP, rather than duplicated as separate files.

## Reuse
Download and extract the archive, open the [executed notebook](../notebooks/tiny-transformer.ipynb), and use its TinyTransformer architecture with config.json, vocabulary.json and selected_model.pt. The saved notebook demonstrates checkpoint reload and matching logits. Load trusted checkpoints with weights_only=True. The binary itself was not independently executed again outside Colab.

[Configuration](config.json) | [Vocabulary](vocabulary.json) | [Experiment metadata](experiment_metadata.json) | [Full archive checksums](SHA256SUMS.txt)

GitHub verification, 1 December 2026: the repository ZIP matches the original local file's Git blob SHA-1 and exact size (1,597,658 bytes). The original local archive passed CRC and SHA-256 rechecks. GitHub repository access is sufficient; separate Drive access is unnecessary.
