"""Build a persistent index from every PDF in a folder."""
import argparse
import json
from pathlib import Path
from rag_core import ROOT, make_chunks, build_index

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", type=Path, default=ROOT/"data")
    args = parser.parse_args()
    paths = sorted(args.data.glob("*.pdf"))
    if not paths:
        raise SystemExit("No PDFs found. Add approved PDFs or run src/create_demo_docs.py.")
    chunks = make_chunks([(f.name, f.read_bytes()) for f in paths])
    _, manifest = build_index(chunks, persistent=True)
    print(json.dumps(manifest, indent=2))

if __name__ == "__main__":
    main()
