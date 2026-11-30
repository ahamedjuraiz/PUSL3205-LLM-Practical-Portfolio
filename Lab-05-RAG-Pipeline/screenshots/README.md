# Verified application and execution screenshots

All seven original student screenshots inspected in conversation and present in the repository tree at commit `b69b1a2534c86d46fff12bf1e96813d815f9c10f`. The six additional PNGs were verified by filename and repository presence, not independently byte-hashed against the conversation attachments.

| Screenshot | Evidence |
|---|---|
| [01-environment-check.png](01-environment-check.png) | Environment check passed; Python 3.12.10, models and 1,024-dimensional embeddings. |
| [02-document-ingestion.png](02-document-ingestion.png) | Four PDFs, 24 chunks, matching Group 1 collection signature. |
| [03-dense-retrieval.png](03-dense-retrieval.png) | Correct fee and loan period; retrieval 3.64 s, total 39.77 s. |
| [04-hybrid-retrieval.png](04-hybrid-retrieval.png) | Correct fee and appropriate partial abstention; retrieval 2.26 s, total 29.41 s. |
| [05-cross-encoder-reranking.png](05-cross-encoder-reranking.png) | Correct fee and loan period; retrieval 55.20 s, total 79.98 s. |
| [06-evaluation-results.png](06-evaluation-results.png) | Saved comparison JSON summary displayed in PowerShell; metrics match prior experiment. |
| [multiple-pdf-upload.png](multiple-pdf-upload.png) | Two uploaded PDFs, 12 chunks, correct multi-document answer. |

The new UI timings are separate single-request observations, not benchmark replacements. The unusually high reranking latency has an unverified cause. Evidence expanders are collapsed; the earlier [text transcripts](../results/streamlit_test_evidence.md) preserve source excerpts. Group live demonstration remains unconfirmed.

Audit recheck, 30 November 2026: six newly compared local PNG Git blob hashes exactly match the repository tree, and the earlier multiple-PDF upload hash also matches. All seven original screenshots now have byte-identity evidence.
