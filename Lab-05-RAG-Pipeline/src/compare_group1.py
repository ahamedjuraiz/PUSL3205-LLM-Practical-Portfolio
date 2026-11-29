"""Paired evaluation; fixed k=5, shared index, prompt and LLM."""
import argparse
import csv
import json
import random
import time
from pathlib import Path
from rag_core import ROOT, open_index, answer_question, LLM_MODEL, PROMPT_VERSION
from hybrid import HybridRetriever, reranker, METHODS, RERANK_MODEL, CANDIDATES, RRF_CONSTANT, RERANK_LIMIT

def retrieval_metrics(ranked, expected):
    if not expected:
        return None, None
    return len(expected.intersection(ranked))/len(expected), next(
        (1/i for i,p in enumerate(ranked,1) if p in expected),0.0)

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--questions",type=Path,default=ROOT/"evaluation"/"group1_questions.json")
    parser.add_argument("--output",type=Path,default=ROOT/"results"/"group1_comparison.json")
    parser.add_argument("--retrieval-only",action="store_true",help="Smoke test only; full run required for answer correctness")
    args=parser.parse_args()
    store,manifest=open_index()
    questions=json.loads(args.questions.read_text(encoding="utf-8"))
    raw=store.get(include=["metadatas"])
    actual={(m["source"],m["page"]) for m in raw["metadatas"]}
    expected={(s["source"],s["page"]) for q in questions for s in q["support"]}
    if not expected.issubset(actual) or manifest["chunks"]<=5:
        raise SystemExit("Ingest the matching Group 1 corpus before evaluation.")
    start=time.perf_counter()
    retriever=HybridRetriever(store)
    bm25_setup=time.perf_counter()-start
    start=time.perf_counter()
    reranker()
    reranker_setup=time.perf_counter()-start
    # Untimed warm-up; excludes startup/download from measured latency.
    warm="How do students access university services?"
    for method in METHODS:
        if args.retrieval_only:
            retriever.retrieve(warm,k=5,method=method)
        else:
            answer_question(store,warm,k=5,retriever=retriever,method=method)
    rng=random.Random(42)
    rows=[]
    for q in questions:
        order=list(METHODS)
        rng.shuffle(order)
        for method in order:
            if args.retrieval_only:
                t=time.perf_counter()
                docs=retriever.retrieve(q["question"],5,method)
                dt=time.perf_counter()-t
                result={"question":q["question"],"method":method,"answer":None,
                        "retrieval_seconds":dt,"total_seconds":None,
                        "sources":[{"source":d.metadata["source"],"page":d.metadata["page"],
                                    "chunk_id":d.metadata["chunk_id"],"text":d.page_content} for d in docs]}
            else:
                result=answer_question(store,q["question"],5,retriever=retriever,method=method)
            gold={(s["source"],s["page"]) for s in q["support"]}
            ranked=[(s["source"],s["page"]) for s in result["sources"]]
            recall,mrr=retrieval_metrics(ranked,gold)
            rows.append({**q,**result,"page_recall_at_5":recall,"reciprocal_rank":mrr})
            print(q["id"],method,"recall",recall,"seconds",round(result["retrieval_seconds"],3),flush=True)
    summaries=[]
    for method in METHODS:
        group=[r for r in rows if r["method"]==method]
        known=[r for r in group if r["support"]]
        summaries.append({"method":method,"questions":len(group),
                          "mean_page_recall_at_5":sum(r["page_recall_at_5"] for r in known)/len(known),
                          "mrr":sum(r["reciprocal_rank"] for r in known)/len(known),
                          "mean_retrieval_seconds":sum(r["retrieval_seconds"] for r in group)/len(group),
                          "mean_total_seconds":None if args.retrieval_only else sum(r["total_seconds"] for r in group)/len(group)})
    report={"index":manifest,"llm":LLM_MODEL,"prompt_version":PROMPT_VERSION,"reranker":RERANK_MODEL,"k":5,
            "dense_and_bm25_candidates_each":CANDIDATES,"rrf_constant":RRF_CONSTANT,
            "rerank_limit":RERANK_LIMIT,"retrieval_only":args.retrieval_only,
            "bm25_setup_seconds":bm25_setup,"reranker_setup_seconds":reranker_setup,
            "summary":summaries,"rows":rows}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(report,indent=2,ensure_ascii=False),encoding="utf-8")
    if not args.retrieval_only:
        review=args.output.with_name(args.output.stem+"_review.csv")
        with review.open("w",encoding="utf-8-sig",newline="") as handle:
            fields=["id","method","question","reference","answer","correctness","abstention_correct","notes"]
            writer=csv.DictWriter(handle,fieldnames=fields)
            writer.writeheader()
            for row in rows:
                writer.writerow({key:row.get(key,"") for key in fields})
        print("Manual answer review:",review)
    print(json.dumps(summaries,indent=2))
if __name__=="__main__":
    main()
