# From Naive RAG to Intelligent University Knowledge Retrieval — Group 1

## Objective
Investigate whether lexical and dense retrieval with rank fusion and reranking improve retrieval and answer quality over a dense baseline, and quantify the latency trade-off.

## Methodology
Use the shared 900-character/150-overlap chunks, Qwen3 embeddings, ChromaDB and Llama 3.2 3B. Compare A (dense), B (BM25 + dense + RRF) and C (B + MiniLM cross encoder). Final k=5. Same 20 questions, 24 synthetic source pages, same prompt and generation parameters. Record startup separately; warm up, randomize method order per question. CPU-first Windows 11 laptop, 16 GB RAM, Intel UHD 620 (student reported; actual environment pending).

## Evaluation
Page-level Recall@5 and MRR for 17 answerable questions; manual correctness on answerable questions, abstention on three unknown questions; retrieval and total latency across all questions.

## Results and discussion
Pending execution. Populate from comparison JSON and manual scoring. Discuss whether exact terms and codes benefit from BM25, whether reranking changes the order and whether additional compute is justified. No improvement is asserted in advance.

## Limitations
Synthetic short documents, small sample, no independent external corpus, one hardware environment, single measured run and manual judging. Reranker scores and retrieved citations do not guarantee grounded answers. Document extraction excludes scanned PDFs. Multi-source questions can require several evidence pages.

## Demonstration
Pending actual group demonstration. Show same question in A/B/C, inspect source pages, upload multiple PDFs, show metrics and a case where the system fails or abstains. Capture genuine screenshots and record actual group activity after it occurs.
