"""Run baseline on the fictional corpus; calculate page-level retrieval metrics.

Answer correctness and abstention must be reviewed manually, not inferred from recall.
"""
import argparse
import json
import csv
from pathlib import Path
from rag_core import ROOT, open_index, answer_question

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--questions", type=Path, default=ROOT/"evaluation"/"demo_questions.json")
    parser.add_argument("--output", type=Path, default=ROOT/"results"/"baseline_evaluation.json")
    args = parser.parse_args()
    store, manifest = open_index()
    questions = json.loads(args.questions.read_text(encoding="utf-8"))
    expected_sources = {s["source"] for q in questions for s in q["support"]}
    if not expected_sources.issubset(manifest["sources"]):
        raise SystemExit("Index does not contain all reference sources. Ingest the matching corpus.")
    rows = []
    for q in questions:
        result = answer_question(store, q["question"], k=5)
        expected = {(s["source"], s["page"]) for s in q["support"]}
        ranked = [(s["source"], s["page"]) for s in result["sources"]]
        recall = len(expected.intersection(ranked))/len(expected) if expected else None
        mrr = next((1/rank for rank, page in enumerate(ranked, 1) if page in expected), 0) if expected else None
        rows.append({**q, **result, "page_recall_at_5": recall, "reciprocal_rank": mrr,
                     "manual_correctness": None, "manual_abstention": None})
        print(q["id"], result["answer"])
    known = [r for r in rows if r["page_recall_at_5"] is not None]
    summary = {"mean_page_recall_at_5": sum(r["page_recall_at_5"] for r in known)/len(known) if known else None,
               "mrr": sum(r["reciprocal_rank"] for r in known)/len(known) if known else None,
               "mean_retrieval_seconds": sum(r["retrieval_seconds"] for r in rows)/len(rows),
               "mean_total_seconds": sum(r["total_seconds"] for r in rows)/len(rows)}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps({"index": manifest, "summary": summary, "rows": rows},
                                      indent=2, ensure_ascii=False), encoding="utf-8")
    review = args.output.with_name(args.output.stem+"_review.csv")
    with review.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["id","question","reference","answer","manual_correctness","manual_abstention","review_notes"])
        writer.writeheader()
        for row in rows:
            writer.writerow({k: row.get(k, "") for k in writer.fieldnames})
    print(json.dumps(summary, indent=2))
    print("Review actual answers manually:", review)

if __name__ == "__main__":
    main()
