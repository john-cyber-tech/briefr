"""
pptx_exporter.py — Generate a PowerPoint deck from the summaries list.

The deck is produced by a small Node.js script (pptx_builder.js) that uses
pptxgenjs.  This module serialises the summaries to JSON, calls the script
via subprocess, and writes the resulting .pptx file.
"""

import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any


# Path to the Node builder script (same directory as this file)
_BUILDER_JS = Path(__file__).parent / "pptx_builder.js"


def export_to_pptx(summaries: list[dict[str, Any]], output_path: Path) -> None:
    """Write a .pptx file to *output_path* from *summaries*."""

    if not _BUILDER_JS.exists():
        raise RuntimeError(
            f"pptx_builder.js not found at {_BUILDER_JS}.\n"
            "Ensure all project files are in the same directory."
        )

    node_bin = shutil.which("node") or shutil.which("nodejs")
    if not node_bin:
        raise RuntimeError(
            "Node.js is required to export PowerPoint files.\n"
            "Install it from https://nodejs.org and try again."
        )

    # Write summaries to a temp JSON file that the Node script reads
    with tempfile.NamedTemporaryFile(
        mode="w", suffix=".json", delete=False, encoding="utf-8"
    ) as tmp:
        json.dump(summaries, tmp, ensure_ascii=False)
        tmp_path = tmp.name

    try:
        result = subprocess.run(
            [node_bin, str(_BUILDER_JS), tmp_path, str(output_path.resolve())],
            capture_output=True,
            text=True,
        )
        if result.returncode != 0:
            raise RuntimeError(
                f"pptx_builder.js failed (exit {result.returncode}):\n"
                f"{result.stderr or result.stdout}"
            )
    finally:
        os.unlink(tmp_path)
