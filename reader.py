"""
reader.py — Extract plain text from PDF, DOCX, and text/markdown files.
"""

from pathlib import Path


def extract_text(filepath: Path) -> str:
    """Dispatch to the correct extractor based on file extension."""
    ext = filepath.suffix.lower()
    try:
        if ext == ".pdf":
            return _read_pdf(filepath)
        elif ext in {".docx", ".doc"}:
            return _read_docx(filepath)
        elif ext in {".txt", ".md", ".markdown"}:
            return _read_text(filepath)
        else:
            return ""
    except Exception as exc:
        print(f"            ⚠  Could not read '{filepath.name}': {exc}")
        return ""


# ── PDF ──────────────────────────────────────────────────────────────────────

def _read_pdf(filepath: Path) -> str:
    try:
        import PyPDF2
        text_parts = []
        with open(filepath, "rb") as fh:
            reader = PyPDF2.PdfReader(fh)
            for page in reader.pages:
                page_text = page.extract_text() or ""
                text_parts.append(page_text)
        return "\n".join(text_parts)
    except ImportError:
        pass  # fall through to pymupdf

    try:
        import fitz  # pymupdf
        doc = fitz.open(str(filepath))
        return "\n".join(page.get_text() for page in doc)
    except ImportError:
        raise RuntimeError(
            "No PDF library found. Install one:\n"
            "    pip install PyPDF2\n"
            "  or\n"
            "    pip install pymupdf"
        )


# ── DOCX ─────────────────────────────────────────────────────────────────────

def _read_docx(filepath: Path) -> str:
    try:
        from docx import Document
    except ImportError:
        raise RuntimeError(
            "python-docx is required for DOCX files.\n"
            "Install it with:  pip install python-docx"
        )
    doc = Document(str(filepath))
    paragraphs = [p.text for p in doc.paragraphs if p.text.strip()]
    return "\n".join(paragraphs)


# ── Plain text / Markdown ─────────────────────────────────────────────────────

def _read_text(filepath: Path) -> str:
    for encoding in ("utf-8", "utf-8-sig", "latin-1"):
        try:
            return filepath.read_text(encoding=encoding)
        except UnicodeDecodeError:
            continue
    raise RuntimeError(f"Could not decode '{filepath.name}' with any known encoding.")
