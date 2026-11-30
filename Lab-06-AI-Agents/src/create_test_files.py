"""Populate a disposable sandbox with two genuine minimal PDF fixtures."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "sandbox"
ROOT.mkdir(exist_ok=True)

def make_pdf(text):
    stream = ("BT /F1 12 Tf 50 750 Td ("+text+") Tj ET").encode("ascii")
    objects = [b"<< /Type /Catalog /Pages 2 0 R >>",
               b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
               b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Resources << /Font << /F1 4 0 R >> >> /Contents 5 0 R >>",
               b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>",
               b"<< /Length "+str(len(stream)).encode()+b" >>\nstream\n"+stream+b"\nendstream"]
    pdf = bytearray(b"%PDF-1.4\n")
    offsets = [0]
    for i,obj in enumerate(objects,1):
        offsets.append(len(pdf))
        pdf.extend(str(i).encode()+b" 0 obj\n"+obj+b"\nendobj\n")
    xref = len(pdf)
    pdf.extend(b"xref\n0 6\n0000000000 65535 f \n")
    for offset in offsets[1:]:
        pdf.extend(f"{offset:010d} 00000 n \n".encode())
    pdf.extend(f"trailer\n<< /Size 6 /Root 1 0 R >>\nstartxref\n{xref}\n%%EOF\n".encode())
    return bytes(pdf)

for name,text in [("sample-handbook.pdf","Fictional lab handbook"),("sample-library.pdf","Fictional library guide")]:
    target=ROOT/name
    if not target.exists():
        with target.open("xb") as stream:
            stream.write(make_pdf(text))
    print("Fixture:",name)
print("Sandbox ready:",ROOT)
