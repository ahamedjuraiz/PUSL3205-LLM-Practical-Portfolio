"""Local Streamlit UI. Uploaded PDFs are indexed in a per-session collection."""
import hashlib
import streamlit as st
from hybrid import HybridRetriever
from rag_core import ROOT, make_chunks, build_index, open_index, answer_question

st.set_page_config(page_title="University Knowledge Assistant", page_icon="📚")
st.title("University Knowledge Assistant")
st.caption("Group 1 — Dense / Hybrid / Hybrid + Reranking")
method = st.sidebar.selectbox("Retrieval method", ["dense","hybrid","rerank"], format_func=lambda x: {"dense":"A — Dense baseline","hybrid":"B — BM25 + dense + RRF","rerank":"C — Hybrid + cross-encoder"}[x])
st.info("Use only approved documents. The sample corpus is fictional. Answers may be incorrect; check source excerpts.")
mode = st.sidebar.radio("Document source", ["Local indexed PDFs", "Upload PDFs"])
k = st.sidebar.slider("Retrieved chunks", 1, 10, 5)
if mode == "Upload PDFs":
    uploaded = st.sidebar.file_uploader("Upload one or more PDFs",
                                       type="pdf", accept_multiple_files=True)
    files = [(f.name, f.getvalue()) for f in uploaded]
    if not files:
        st.stop()
    signature = tuple((name, hashlib.sha256(content).hexdigest()) for name, content in files)
    if st.sidebar.button("Index uploaded PDFs"):
        try:
            with st.spinner("Extracting and embedding documents..."):
                store, manifest = build_index(make_chunks(files), persistent=False)
            st.session_state.upload_index = (signature, store, manifest)
            st.session_state.messages = []
        except Exception as exc:
            st.error(f"Indexing failed: {exc}")
    current = st.session_state.get("upload_index")
    if not current or current[0] != signature:
        st.warning("Click Index uploaded PDFs before asking questions.")
        st.stop()
    _, store, manifest = current
else:
    try:
        store, manifest = open_index()
    except Exception as exc:
        st.warning(f"Persistent index unavailable: {exc}")
        st.stop()

corpus = (mode, manifest["signature"], method)
if method != "dense":
    cached = st.session_state.get("hybrid_retriever")
    if not cached or cached[0] != (mode, manifest["signature"]):
        cached = ((mode, manifest["signature"]), HybridRetriever(store))
        st.session_state.hybrid_retriever = cached
    retriever = cached[1]
else:
    retriever = None
if st.session_state.get("active_corpus") != corpus:
    st.session_state.active_corpus = corpus
    st.session_state.messages = []
st.sidebar.write(f"{manifest['chunks']} chunks")
st.sidebar.write(manifest["sources"])
if st.sidebar.button("Clear conversation"):
    st.session_state.messages = []

def show_result(result):
    st.write(result["answer"])
    st.caption(f"Method: {result['method']} | Retrieval: {result['retrieval_seconds']:.2f}s | Total: {result['total_seconds']:.2f}s")
    with st.expander("Retrieved evidence (not automatically verified citations)"):
        for source in result["sources"]:
            st.write(f"[{source['label']}] {source['source']} — page {source['page']}")
            st.text(source["text"])

for item in st.session_state.messages:
    with st.chat_message("user"):
        st.write(item["question"])
    with st.chat_message("assistant"):
        show_result(item)

question = st.chat_input("Ask a standalone question about the indexed documents")
if question:
    with st.chat_message("user"):
        st.write(question)
    with st.chat_message("assistant"):
        try:
            with st.spinner("Retrieving and generating..."):
                result = answer_question(store, question, k, retriever= retriever, method=method)
            show_result(result)
            st.session_state.messages.append(result)
        except Exception as exc:
            st.error(f"Request failed: {exc}")
