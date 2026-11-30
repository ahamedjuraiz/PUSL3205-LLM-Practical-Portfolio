# LoRA adapter and original archive

[Original lab04_results.zip — restricted Google Drive](https://drive.google.com/file/d/1WnX3yPogT6klD0xojdvgOuruyUKlz50i/view?usp=drivesdk)

- ZIP size: 7,352,997 bytes; all 21 files present; CRC check passed.
- ZIP SHA-256: 3da790c62037461c818a8e243c99189e17b608e8d2f173cb7cd19af3d4c442e5
- Adapter file: adapter/adapter_model.safetensors (6,570,456 bytes)
- Adapter SHA-256: 921d100bc79a08730187b3769b2394ab20babcc6d5d887dc8d08ed6fb2482695 (matches Colab)
- Safetensors header: 128 tensors, 1,638,400 parameters.
- Base model: HuggingFaceTB/SmolLM2-360M-Instruct, revision a10cc1512eabd3dde888204e902eca88bddb4951.
- Reload: exact generated response match on one question in Colab.
- [Experiment metadata](experiment_metadata.json) | [Reload check](reload_check.json)

The archive includes the adapter configuration, tokenizer files, original CSV/JSON, charts, environment and datasets. Download and extract it, retrieve the recorded base revision with Transformers, then load the adapter directory with PEFT PeftModel.from_pretrained. See notebook section 9. The base model is not included. The binary adapter was not independently executed outside Colab. Drive upload metadata confirms the same size and restricted sharing; lecturer access must be granted separately if needed.

Audit recheck, 30 November 2026: local supplied original archive again passed CRC and recorded SHA-256 (21 files and one directory entry); Drive metadata confirms 7,352,997 bytes and owner-only permissions. Lecturer Viewer access is still required. Remote ZIP bytes were not independently rehashed.
