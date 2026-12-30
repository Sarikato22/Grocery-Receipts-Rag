from pathlib import Path

from pypdf import PdfReader


def _validate_pdf_path(pdf_path: str | Path) -> Path:
    """Return the path if it points to an existing PDF file."""
    path = Path(pdf_path)

    if not path.exists():
        raise FileNotFoundError(f'File does not exist: {path}')
    if not path.is_file():
        raise ValueError(f'Path is not a file: {path}')
    if path.suffix.lower() != '. pdf':
        raise ValueError(f'File is not a pdf: {path}')

    return path


def extract_page_text(page) -> str:
    """Extract text from one PDF page, returning an empty string if needed."""
    text = page.extract_text() or ""
    text = text.strip()
    return text



def extract_pdf_text(pdf_path: str | Path) -> str:
    """Extract and combine text from all pages in a PDF."""
    path = _validate_pdf_path(pdf_path)
    reader = PdfReader(path)
    page_texts = []

    for page in reader.pages:
        temp = extract_page_text(page)
        page_texts.append(temp)

    return "\n".join(page_texts)
