# Lab 05 — RAG Architecture

**Status:** Baseline implementation prepared; local execution and advanced group assignment pending.

## 1. Laboratory session
PUSL3205 — Large Language Models and Generative AI | Lab 05.

## 2. Objective
Develop a document-grounded university knowledge assistant with local Ollama, LangChain, ChromaDB and Streamlit, support multiple PDFs and user uploads, and evaluate an enhanced retrieval approach against the baseline.

## 3. Tasks and implementation
The baseline uses PyMuPDF page extraction, recursive fixed-size character chunking (900 characters, 150 overlap), Qwen3 Embedding 0.6B, Chroma dense top-5 similarity search and Llama 3.2 3B. Sources include filename, page and chunk ID. The model is prompted to abstain when evidence is insufficient; this behavior is not guaranteed. The UI displays retrieved excerpts, not automatically validated citations. Uploaded documents are indexed in session memory instead of being added to the persistent local corpus. Scanned or encrypted PDFs are not supported. Questions are standalone, not contextual follow-ups.

### Windows PowerShell setup
From this directory:

```powershell
py -3.12 -m venv rag_env
.\rag_env\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.in
python -c "import chromadb; print('ChromaDB installed successfully')"
python -m pip freeze > requirements.txt
ollama pull llama3.2:3b
ollama pull qwen3-embedding:0.6b
ollama list
python src/check_environment.py
```

Install Python 3.12 and Ollama first if unavailable. Start Ollama if the local service is not running. On macOS/Linux use python3.12 and source rag_env/bin/activate instead. The requirements.in list is the installation specification; requirements.txt is generated from the actual environment as the lab requires.

### Smoke test and evaluation
No authorised university handbook has been supplied. The two generated PDFs are explicitly fictional, with a 10-question test set (8 answerable, 2 unanswerable). This is a repeatable baseline smoke test, not a substitute for the group's academic-document evaluation.

```powershell
python src/create_demo_docs.py
python src/ingest.py --data data/demo
python src/rag_pipeline.py "What prerequisite is required for DS301?"
python src/evaluate.py
python -m streamlit run src/app.py
```

For real authorised documents, put PDFs directly in data/ and run python src/ingest.py. Alternatively upload multiple PDFs in the Streamlit sidebar. Do not commit confidential or copyrighted university documents without permission. Use a matching question/reference dataset for real documents. The demo corpus has only four pages, so top-5 retrieval metrics are not a meaningful stress test of advanced retrieval; use a larger corpus and harder queries for the group comparison.

## 4. Results and evidence
Pending actual local execution. Save the generated requirements.txt, console evidence, evaluation JSON and manually reviewed answer table, plus genuine UI screenshots. No metrics or screenshots have been fabricated.

## 5. Observations
Pending actual retrieval/generation tests. Investigate retrieval relevance, source attribution, unsupported answers, latency and limitations of fixed-size chunking.

## 6. Learning outcomes
To be reviewed after actual execution and group evaluation.

## Advanced group activity
[Assignment and deliverables](advanced-rag/README.md). The assigned Lab 05 group is not confirmed. Lab 02 Group 6 does not map to Lab 05's five groups.

## References
- PUSL3205 Lab Sheet 5.
- https://ollama.com/library/llama3.2
- https://ollama.com/library/qwen3-embedding
- https://docs.langchain.com/oss/python/integrations/embeddings
- https://reference.langchain.com/python/langchain-chroma/vectorstores/Chroma/similarity_search
