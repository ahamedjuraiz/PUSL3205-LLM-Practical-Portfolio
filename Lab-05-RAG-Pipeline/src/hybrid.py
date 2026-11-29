"""Group 1: BM25 + dense candidates, RRF and optional cross-encoder reranking."""
import re
from collections import defaultdict
from functools import lru_cache
from langchain_core.documents import Document
from rank_bm25 import BM25Okapi

RERANK_MODEL = "cross-encoder/ms-marco-MiniLM-L2-v2"
METHODS = ("dense", "hybrid", "rerank")
CANDIDATES = 15
RRF_CONSTANT = 60
RERANK_LIMIT = 20

def tokenize(text):
    return re.findall(r"\w+", text.casefold())

@lru_cache(maxsize=1)
def reranker():
    from sentence_transformers import CrossEncoder
    return CrossEncoder(RERANK_MODEL, device="cpu", max_length=384)

def reciprocal_rank_fusion(rankings, constant=RRF_CONSTANT):
    scores = defaultdict(float)
    for ranking in rankings:
        for rank, key in enumerate(dict.fromkeys(ranking), 1):
            scores[key] += 1.0 / (constant + rank)
    return sorted(scores, key=lambda key: (-scores[key], key))

class HybridRetriever:
    def __init__(self, store):
        self.store = store
        raw = store.get(include=["documents", "metadatas"])
        self.docs = {key: Document(page_content=text, metadata=meta)
                     for key, text, meta in zip(raw["ids"], raw["documents"], raw["metadatas"])}
        self.keys = sorted(self.docs)
        if not self.keys:
            raise ValueError("Empty index")
        self.tokens = [tokenize(self.docs[key].page_content) for key in self.keys]
        self.bm25 = BM25Okapi(self.tokens)

    def retrieve(self, question, k=5, method="rerank"):
        if method not in METHODS or not question.strip():
            raise ValueError("Invalid method or empty question")
        if method == "dense":
            return self.store.similarity_search(question, k=min(k,len(self.keys)))
        n = min(CANDIDATES, len(self.keys))
        dense = self.store.similarity_search(question, k=n)
        dense_ids = [doc.metadata["chunk_id"] for doc in dense]
        terms = tokenize(question)
        scores = self.bm25.get_scores(terms)
        termset = set(terms)
        # Exclude documents with zero lexical overlap, even when BM25 scores tie.
        lexical = [i for i, tokens in enumerate(self.tokens) if termset.intersection(tokens)]
        lexical.sort(key=lambda i: (-float(scores[i]), self.keys[i]))
        sparse_ids = [self.keys[i] for i in lexical[:n]]
        fused = reciprocal_rank_fusion([dense_ids, sparse_ids])
        if method == "hybrid":
            return [self.docs[key] for key in fused[:k]]
        candidates = fused[:RERANK_LIMIT]
        if not candidates:
            return []
        values = reranker().predict([(question,self.docs[key].page_content) for key in candidates],
                                    batch_size=4, show_progress_bar=False)
        ranked = sorted(range(len(candidates)), key=lambda i: (-float(values[i]), i))
        return [self.docs[candidates[i]] for i in ranked[:k]]
