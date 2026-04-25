"""
reader.py — Extract plain text from PDF, DOCX, and text/markdown files.

Supports three document families:
    - PDF   (.pdf)              via PyPDF2, with pymupdf as a fallback
    - Word  (.docx, .doc)       via python-docx
    - Text  (.txt, .md, .markdown)  read directly with encoding auto-detection

All public access goes through extract_text(), which dispatches to the
appropriate private reader based on file extension.
"""

from pathlib import Path


def extract_text(filepath: Path) -> str:
    """Extract and return the plain-text content of a document.

    Dispatches to the correct reader based on the file's extension.
    Any extraction error is caught, printed as a warning, and an empty
    string is returned so the calling pipeline can skip the file gracefully.

    Args:
        filepath: Path to the document to read.

    Returns:
        The document's text content as a single string, or an empty string
        if the file type is unsupported or extraction fails.
    """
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


# ── PDF ───────────────────────────────────────────────────────────────────────

def _read_pdf(filepath: Path) -> str:
    """Extract text from a PDF file.

    Tries PyPDF2 first; falls back to pymupdf (fitz) if PyPDF2 is not
    installed. Raises RuntimeError if neither library is available.

    Args:
        filepath: Path to the PDF file.

    Returns:
        Concatenated text from all pages, separated by newlines.

    Raises:
        RuntimeError: If no supported PDF library is installed.
    """
    # Primary: PyPDF2 (listed in requirements.txt)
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
        pass  # PyPDF2 not installed; try the fallback below

    # Fallback: pymupdf (optional dependency, not in requirements.txt)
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


# ── DOCX ──────────────────────────────────────────────────────────────────────

def _read_docx(filepath: Path) -> str:
    """Extract text from a Microsoft Word (.docx / .doc) file.

    Reads all non-empty paragraphs in document order and joins them with
    newlines. Table content and headers/footers are not extracted.

    Args:
        filepath: Path to the Word document.

    Returns:
        Paragraph text joined by newlines.

    Raises:
        RuntimeError: If python-docx is not installed.
    """
    try:
        from docx import Document
    except ImportError:
        raise RuntimeError(
            "python-docx is required for DOCX files.\n"
            "Install it with:  pip install python-docx"
        )
    doc = Document(str(filepath))
    # Filter out blank paragraphs to avoid excessive whitespace in output.
    paragraphs = [p.text for p in doc.paragraphs if p.text.strip()]
    return "\n".join(paragraphs)


# ── Plain text / Markdown ─────────────────────────────────────────────────────

def _read_text(filepath: Path) -> str:
    """Read a plain-text or Markdown file with automatic encoding detection.

    Tries encodings in order: UTF-8, UTF-8-BOM, then Latin-1.
    Latin-1 is a final catch-all that accepts every byte value, so it will
    not raise UnicodeDecodeError, but may produce garbled characters for
    truly binary files.

    Args:
        filepath: Path to the text or Markdown file.

    Returns:
        The full file content as a string.

    Raises:
        RuntimeError: If all encoding attempts fail (should be very rare).
    """
    for encoding in ("utf-8", "utf-8-sig", "latin-1"):
        try:
            return filepath.read_text(encoding=encoding)
        except UnicodeDecodeError:
            continue
    raise RuntimeError(f"Could not decode '{filepath.name}' with any known encoding.")
