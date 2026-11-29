"""Command-line retrieval and generation using the persistent index."""
import argparse
import json
from rag_core import open_index, answer_question

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("question")
    parser.add_argument("--k", type=int, default=5, choices=range(1, 11))
    args = parser.parse_args()
    store, _ = open_index()
    print(json.dumps(answer_question(store, args.question, args.k),
                     indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()
