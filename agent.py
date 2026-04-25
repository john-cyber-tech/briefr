#!/usr/bin/env python3
"""
briefr — AI-powered report summarisation agent
------------------------------------------------
Scans a directory for PDF, DOCX, and text/markdown files,
summarises each one with Claude, prints results to the terminal,
and optionally exports a PowerPoint deck.

Usage:
    python agent.py <reports_dir> [--pptx output.pptx]

Examples:
    python agent.py ./reports
    python agent.py ./reports --pptx summaries.pptx
    python agent.py ./reports --model claude-opus-4-5
"""

import argparse
import os
import sys
from pathlib import Path

from reader import extract_text
from summariser import summarise_report
from printer import print_summaries
from pptx_exporter import export_to_pptx


SUPPORTED_EXTENSIONS = {".pdf", ".docx", ".doc", ".txt", ".md", ".markdown"}


def discover_reports(directory: Path) -> list[Path]:
    """Return all supported report files found in *directory* (non-recursive)."""
    files = [
        f for f in sorted(directory.iterdir())
        if f.is_file() and f.suffix.lower() in SUPPORTED_EXTENSIONS
    ]
    return files


def run(reports_dir: str, pptx_output: str | None, model: str) -> None:
    directory = Path(reports_dir)
    if not directory.is_dir():
        sys.exit(f"[ERROR] '{reports_dir}' is not a directory.")

    files = discover_reports(directory)
    if not files:
        sys.exit(f"[ERROR] No supported files found in '{reports_dir}'.\n"
                 f"        Supported types: {', '.join(sorted(SUPPORTED_EXTENSIONS))}")

    print(f"\n📂  Found {len(files)} report(s) in '{directory}'\n")

    summaries = []
    for i, filepath in enumerate(files, 1):
        print(f"[{i}/{len(files)}] Reading  : {filepath.name}")
        text = extract_text(filepath)
        if not text.strip():
            print(f"            ⚠  Skipping (no readable text extracted)\n")
            continue

        print(f"            Summarising …")
        summary = summarise_report(filepath.name, text, model=model)
        summaries.append(summary)
        print(f"            ✓  Done\n")

    if not summaries:
        sys.exit("[ERROR] No summaries were produced.")

    print_summaries(summaries)

    if pptx_output:
        out_path = Path(pptx_output)
        print(f"\n📊  Exporting PowerPoint → {out_path}")
        export_to_pptx(summaries, out_path)
        print(f"    ✓  Saved: {out_path.resolve()}\n")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="briefr — AI-powered report summarisation agent.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    parser.add_argument("reports_dir", help="Path to the directory containing reports")
    parser.add_argument("--pptx", metavar="FILE", help="Export summaries to a PowerPoint file")
    parser.add_argument(
        "--model",
        default="claude-sonnet-4-5",
        help="Claude model to use (default: claude-sonnet-4-5)",
    )
    args = parser.parse_args()

    run(args.reports_dir, args.pptx, args.model)


if __name__ == "__main__":
    main()
