"""Generate the reproducible synthetic Group 1 corpus from source-controlled JSON."""
import json
import pymupdf
from rag_core import ROOT

def main():
    corpus=json.loads((ROOT/"advanced-rag"/"corpus.json").read_text(encoding="utf-8"))
    folder=ROOT/"data"/"group1"
    folder.mkdir(parents=True, exist_ok=True)
    for filename,pages in corpus.items():
        target=folder/filename
        with pymupdf.open() as doc:
            for title,text in pages:
                page=doc.new_page()
                page.insert_text((45,55),"FICTIONAL RIVERSTONE UNIVERSITY - TEST CORPUS",fontsize=11)
                page.insert_text((45,95),title,fontsize=17)
                if page.insert_textbox(pymupdf.Rect(45,125,550,740),text,fontsize=12)<0:
                    raise RuntimeError("Text did not fit")
            if target.exists():
                target.unlink()
            doc.save(target)
        print(filename, len(pages), "pages")
if __name__=="__main__":
    main()
