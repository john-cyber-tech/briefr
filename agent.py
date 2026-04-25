#!/usr/bin/env python3
"""
briefr — AI-powered report summarisation tool
----------------------------------------------
Scans a directory for PDF, DOCX, and text/markdown files, summarises each one
using the Anthropic Claude API, prints the results to the terminal, and
optionally exports a formatted PowerPoint deck.

Usage:
    python agent.py <reports_dir> [--pptx output.pptx] [--model <model-id>]

Examples:
    python agent.py ./reports
    python agent.py ./reports --pptx summaries.pptx
    python agent.py ./reports --model claude-opus-4-6

Environment:
    ANTHROPIC_API_KEY  Required. Your Anthropic API key.
                       Store in a .env file and run: source .env
"""

import argparse
import os
import sys
from pathlib import Path

from reader import extract_text
from summariser import summarise_report
from printer import print_summaries
from pptx_exporter import export_to_pptx


# File extensions that briefr can read and summarise.
SUPPORTED_EXTENSIONS = {".pdf", ".docx", ".doc", ".txt", ".md", ".markdown"}


def discover_reports(directory: Path) -> list[Path]:
    """Return a sorted list of supported report files in *directory*.

    Searches only the immediate directory (non-recursive) and filters
    by the extensions defined in SUPPORTED_EXTENSIONS.

    Args:
        directory: Path to the directory to scan.

    Returns:
        Alphabetically sorted list of matching file paths.
    """
    return [
        f for f in sorted(directory.iterdir())
        if f.is_file() and f.suffix.lower() in SUPPORTED_EXTENSIONS
    ]


def run(reports_dir: str, pptx_output: str | None, model: str) -> None:
    """Orchestrate the full summarisation pipeline.

    Steps:
        1. Validate and scan the reports directory.
        2. Extract text from each supported file.
        3. Send each document to Claude for summarisation.
        4. Print all summaries to the terminal.
        5. Optionally export summaries to a PowerPoint file.

    Args:
        reports_dir:  Path (as string) to the directory containing reports.
        pptx_output:  Optional path for the PowerPoint output file.
                      Pass None to skip PowerPoint export.
        model:        Claude model identifier to use for summarisation.

    Exits:
        Calls sys.exit() with an error message if the directory is invalid,
        contains no supported files, or produces no summaries.
    """
    directory = Path(reports_dir)
    if not directory.is_dir():
        sys.exit(f"[ERROR] '{reports_dir}' is not a directory.")

    files = discover_reports(directory)
    if not files:
        sys.exit(
            f"[ERROR] No supported files found in '{reports_dir}'.\n"
            f"        Supported types: {', '.join(sorted(SUPPORTED_EXTENSIONS))}"
        )

    print(f"\n📂  Found {len(files)} report(s) in '{directory}'\n")

    summaries = []
    for i, filepath in enumerate(files, 1):
        print(f"[{i}/{len(files)}] Reading  : {filepath.name}")

        # Extract raw text; skip files that yield no readable content.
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

    # PowerPoint export is optional; only runs when --pptx is supplied.
    if pptx_output:
        out_path = Path(pptx_output)
        print(f"\n📊  Exporting PowerPoint → {out_path}")
        export_to_pptx(summaries, out_path)
        print(f"    ✓  Saved: {out_path.resolve()}\n")


def main() -> None:
    """Parse command-line arguments and launch the summarisation pipeline."""
    parser = argparse.ArgumentParser(
        description="briefr — AI-powered report summarisation agent.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    parser.add_argument(
        "reports_dir",
        help="Path to the directory containing reports",
    )
    parser.add_argument(
        "--pptx",
        metavar="FILE",
        help="Export summaries to a PowerPoint file",
    )
    parser.add_argument(
        "--model",
        default="claude-sonnet-4-5",
        help="Claude model to use (default: claude-sonnet-4-5)",
    )
    args = parser.parse_args()

    run(args.reports_dir, args.pptx, args.model)


if __name__ == "__main__":
    main()
