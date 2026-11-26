
from PyPDF2 import PdfReader


def extract_resume_text(pdf_file):
    """Extract text from an uploaded PDF resume."""

    reader = PdfReader(pdf_file)

    resume_text = ""

    for page in reader.pages:
        page_text = page.extract_text()

        if page_text:
            resume_text += page_text + "\n"

    return resume_text
