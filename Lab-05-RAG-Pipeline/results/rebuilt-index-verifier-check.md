# Post-experiment reproducibility check

Post-experiment reproducibility fix (30 November 2026): the originally evaluated index has a byte-derived signature. Regenerating identical PDFs can change PDF identifiers and therefore the signature. [Verifier](../src/verify_group1_index.py) compares every source/page/chunk text and the chunking/embedding configuration against the 24 unique historical chunks preserved in group1_comparison.json; it rejects mismatches. The content check passed five offline checks using the original report and simulated index records (valid regenerated IDs, altered text, missing record, wrong page, wrong embedding). No new Chroma/Windows/Ollama end-to-end execution was performed. This verifies logical contents, not exact embedding vectors or reproduced rankings.

Observed offline checks:

```
PASS: 24 actual historical chunks, simulated regenerated IDs/signature
PASS: rejects modified text
PASS: rejects missing record
PASS: rejects wrong page
PASS: rejects wrong embedding setting
```

Executed with the student's supplied original group1_comparison.json, using simulated store records derived from its unique retrieved chunks. These are pure function checks, not a Chroma integration test or new RAG benchmark. The scoring CLI path options are a static code change; local runtime not retested.
