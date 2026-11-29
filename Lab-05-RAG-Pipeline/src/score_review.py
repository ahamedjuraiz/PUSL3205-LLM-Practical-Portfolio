"""Aggregate manually reviewed responses. Correctness: 0, 0.5, 1; abstention: 0 or 1."""
import csv
import json
from collections import defaultdict
from pathlib import Path
from rag_core import ROOT

def main():
    report=json.loads((ROOT/"results"/"group1_comparison.json").read_text(encoding="utf-8"))
    if report["retrieval_only"]:
        raise SystemExit("Run full comparison first.")
    gold={(r["id"],r["method"]):r for r in report["rows"]}
    with (ROOT/"results"/"group1_comparison_review.csv").open(encoding="utf-8-sig",newline="") as f:
        reviewed=list(csv.DictReader(f))
    if len(reviewed)!=len(gold) or {(r["id"],r["method"]) for r in reviewed}!=set(gold):
        raise ValueError("Missing or duplicate reviews")
    groups=defaultdict(lambda:{"known":[],"unknown":[]})
    for row in reviewed:
        key=(row["id"],row["method"])
        original=gold[key]
        if any(row[field]!=original[field] for field in ("question","reference","answer")):
            raise ValueError(f"Review changed original response: {key}")
        if original["support"]:
            value=float(row["correctness"])
            if value not in (0,0.5,1):
                raise ValueError("Correctness must be 0, 0.5 or 1")
            groups[row["method"]]["known"].append(value)
        else:
            value=int(row["abstention_correct"])
            if value not in (0,1):
                raise ValueError("Abstention must be 0 or 1")
            groups[row["method"]]["unknown"].append(value)
    summary=[{"method":m,"mean_answer_correctness":sum(g["known"])/len(g["known"]),
              "abstention_accuracy":sum(g["unknown"])/len(g["unknown"])} for m,g in groups.items()]
    (ROOT/"results"/"group1_manual_scores.json").write_text(json.dumps(summary,indent=2),encoding="utf-8")
    print(json.dumps(summary,indent=2))
if __name__=="__main__":
    main()
