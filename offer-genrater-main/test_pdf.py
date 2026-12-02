import os
import tempfile
import docx
from docx2pdf import convert

with tempfile.TemporaryDirectory() as tmpdir:
    docx_path = os.path.join(tmpdir, "test_pdf_local.docx")
    pdf_path = os.path.join(tmpdir, "test_pdf_local.pdf")

    doc = docx.Document()
    doc.add_paragraph("Test")
    doc.save(docx_path)

    convert(docx_path, pdf_path)
    assert os.path.exists(pdf_path), "PDF was not created"
    print("Success docx2pdf, created:", os.path.getsize(pdf_path), "bytes")
