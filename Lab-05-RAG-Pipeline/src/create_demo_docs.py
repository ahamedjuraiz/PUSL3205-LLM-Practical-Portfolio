"""Create a clearly fictional university corpus for repeatable local testing."""
import pymupdf
from rag_core import ROOT

DOCS = {
    "demo_academic_handbook.pdf": [
        ("Academic procedures", "The fictional Riverstone University module registration window opens on 5 January and closes on 16 January. Students request module changes through the Academic Services portal. The standard full-time semester load is 60 credits."),
        ("Assessment and prerequisites", "The fictional module DS301 requires successful completion of DS201. A late coursework submission may be accepted up to five working days after the deadline, subject to the published late penalty. Students must submit extension requests before the original deadline."),
    ],
    "demo_student_services.pdf": [
        ("Library services", "The fictional Riverstone University library opens Monday to Friday from 8 AM to 8 PM. Students may borrow up to six books for 14 days. Renewal requests can be made through the library portal."),
        ("Student support", "The fictional university IT helpdesk is located in Building B, room 204. Support requests are submitted through the IT service portal. The student wellbeing office offers appointments on weekdays through the student services portal."),
    ],
}

def main():
    out = ROOT / "data" / "demo"
    out.mkdir(parents=True, exist_ok=True)
    for filename, pages in DOCS.items():
        with pymupdf.open() as doc:
            for title, text in pages:
                page = doc.new_page()
                page.insert_text((50, 55), "FICTIONAL TEST DOCUMENT — NOT UNIVERSITY POLICY", fontsize=12)
                page.insert_text((50, 100), title, fontsize=16)
                remainder = page.insert_textbox(pymupdf.Rect(50, 135, 545, 740),
                                                text, fontsize=12)
                if remainder < 0:
                    raise RuntimeError("Text did not fit")
            doc.save(out / filename)
        print(out / filename)

if __name__ == "__main__":
    main()
