"""
pptx_exporter.py — Export report summaries to a PowerPoint file.

Acts as a bridge between the Python pipeline and the Node.js PowerPoint
builder. The approach:
    1. Serialise the summaries list to a temporary JSON file.
    2. Spawn a Node.js subprocess to run pptx_builder.js.
    3. pptx_builder.js reads the JSON and writes the .pptx file.
    4. The temporary JSON file is deleted regardless of outcome.

This design keeps PowerPoint generation in Node.js (where pptxgenjs is the
most capable library) while the rest of the pipeline remains in Python.

Dependencies:
    - Node.js 18+ must be installed and on PATH.
    - pptxgenjs must be installed (npm install pptxgenjs or npm install -g pptxgenjs).
    - pptx_builder.js must be in the same directory as this file.
"""

import json
import os
import shutil
import subprocess
import tempfile
from pathlib import Path
from typing import Any


# Resolve the path to pptx_builder.js relative to this file so the module
# works correctly regardless of the working directory when agent.py is run.
_BUILDER_JS = Path(__file__).parent / "pptx_builder.js"


def export_to_pptx(summaries: list[dict[str, Any]], output_path: Path) -> None:
    """Generate a PowerPoint deck from a list of report summaries.

    Serialises *summaries* to a temporary JSON file, then calls
    pptx_builder.js via Node.js subprocess to produce the .pptx file.
    The temporary file is always cleaned up, even if the subprocess fails.

    Args:
        summaries:    List of summary dicts as returned by summarise_report().
        output_path:  Destination path for the .pptx file. The parent
                      directory must already exist.

    Raises:
        RuntimeError: If pptx_builder.js is missing, Node.js is not found
                      on PATH, or the Node.js subprocess exits with an error.
    """
    if not _BUILDER_JS.exists():
        raise RuntimeError(
            f"pptx_builder.js not found at {_BUILDER_JS}.\n"
            "Ensure all project files are in the same directory."
        )

    # Locate the Node.js binary; support both 'node' and 'nodejs' aliases.
    node_bin = shutil.which("node") or shutil.which("nodejs")
    if not node_bin:
        raise RuntimeError(
            "Node.js is required to export PowerPoint files.\n"
            "Install it from https://nodejs.org and try again."
        )

    # Write summaries to a temporary JSON file that the Node script reads.
    # delete=False is required on Windows, where a file cannot be read by
    # another process while it is still open.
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
        # Always remove the temp file, even if the subprocess raised an error.
        os.unlink(tmp_path)
