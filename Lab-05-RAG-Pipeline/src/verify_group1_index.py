"""Check a rebuilt Group 1 index against all 24 historical source chunks."""
import json
from collections import Counter

HISTORICAL_SIGNATURE = "d96ee0b7f287216b02d83b874879a1628d0d21dc57fd45a378f130ae1f0b0d3c"
SETTINGS = ("embedding", "chunk_size", "overlap", "splitter", "sources", "chunks")


def verify_index(manifest, raw, report):
    """Compare logical chunk contents, not PDF bytes or embedding vectors."""
    historical = report["index"]
    if historical["signature"] != HISTORICAL_SIGNATURE or historical["chunks"] != 24:
        raise ValueError("Unexpected historical comparison report.")
    for field in SETTINGS:
        if manifest.get(field) != historical[field]:
            raise ValueError(f"Rebuilt index configuration differs: {field}")
    expected = {}
    for row in report["rows"]:
        for source in row["sources"]:
            key = source["chunk_id"]
            value = (source["source"], source["page"], source["text"])
            if key in expected and expected[key] != value:
                raise ValueError("Historical chunk ID has conflicting contents.")
            expected[key] = value
    if len(expected) != 24:
        raise ValueError("Historical evidence does not cover all 24 chunks.")
    if not (len(raw["ids"]) == len(raw["documents"]) == len(raw["metadatas"]) == 24):
        raise ValueError("Rebuilt index does not contain 24 complete records.")
    actual = Counter((meta["source"], meta["page"], text)
                     for text, meta in zip(raw["documents"], raw["metadatas"]))
    if actual != Counter(expected.values()):
        raise ValueError("Rebuilt index chunk contents differ from historical evidence.")
    return {"status": "ok", "signature": manifest["signature"], "chunks": 24,
            "verification": "historical logical chunk contents and configuration"}


def main():
    from rag_core import ROOT, open_index
    report = json.loads((ROOT / "results" / "group1_comparison.json").read_text(encoding="utf-8"))
    store, manifest = open_index()
    raw = store.get(include=["documents", "metadatas"])
    print(json.dumps(verify_index(manifest, raw, report)))


if __name__ == "__main__":
    main()
