"""Document parsing: convert uploaded files into raw text.

Supports .txt, .pdf, and .docx. Each format has its own extractor; a
dispatcher picks the right one based on file extension.
"""

from pathlib import Path

from pypdf import PdfReader
from docx import Document


def parse_txt(path: Path) -> str:
    """Read a plain-text file and return its contents.

    TODO(you): open the file, read it as UTF-8 text, return the string.
    """
    return path.read_text(encoding="utf-8")


def parse_pdf(path: Path) -> str:
    """Extract text from a PDF.

    TODO(you): create a PdfReader(path), loop over reader.pages, call
    page.extract_text() on each, and join the results with newlines.
    Return the combined text.

    """
    reader = PdfReader(path)
    PAGES = "\n".join(page.extract_text() or "" for page in reader.pages)
    return PAGES


def parse_docx(path: Path) -> str:
    """Extract text from a Word document.

    TODO(you): create Document(path), loop over doc.paragraphs, collect
    each paragraph's .text, join with newlines, return the result.
    """
    doc = Document(path)
    PARAGRAPHS = "\n".join(p.text for p in doc.paragraphs)
    return PARAGRAPHS


def parse_document(path: str | Path) -> str:
    """Dispatch to the correct parser based on file extension.

    TODO(you):
      - convert path to a Path object
      - look at path.suffix.lower()  (e.g. ".pdf")
      - call the matching parser function
      - if the extension isn't supported, raise a ValueError with a
        clear message naming the unsupported extension
    """
    path = Path(path)
    ext = path.suffix.lower()
    if ext == ".txt":
        return parse_txt(path)
    elif ext == ".pdf":
        return parse_pdf(path)
    elif ext == ".docx":
        return parse_docx(path)
    else:
        raise ValueError(f"Unsupported file extension: {ext}")
