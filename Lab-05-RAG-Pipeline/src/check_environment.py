import json
import sys
from urllib.request import urlopen
from importlib.metadata import version
from rag_core import OLLAMA_URL, EMBED_MODEL, LLM_MODEL, embeddings
import chromadb

print("Python:", sys.version)
print("ChromaDB installed:", chromadb.__version__)
for name in ("langchain", "langchain-ollama", "langchain-chroma", "streamlit", "pymupdf"):
    print(name, version(name))
with urlopen(OLLAMA_URL.rstrip("/")+"/api/tags", timeout=15) as response:
    models = json.load(response)["models"]
names = {m["name"] for m in models}
print("Ollama models:", sorted(names))
assert {EMBED_MODEL, LLM_MODEL}.issubset(names), "Pull the specified models first"
print("Embedding dimensions:", len(embeddings().embed_query("Environment smoke test")))
print("Environment checks passed.")
