"""
printer.py — Format and print report summaries to the terminal.

Renders each summary with ANSI colours and word-wrapped text. Colour codes
are standard escape sequences supported by macOS Terminal, Linux terminals,
Windows Terminal, and PowerShell 7+. They are safely ignored by terminals
that do not support them.

Output structure for each report:
    ── [n] Title ──────────────────────────────────
       File: filename.ext  |  ~N words

    Overview
        <wrapped prose>

    Key Points
        •  <point 1>
        •  <point 2>
        ...

    Conclusion
        <wrapped prose>
"""

import textwrap
from typing import Any


# ANSI escape codes for terminal styling.
RESET  = "\033[0m"   # return to default style
BOLD   = "\033[1m"   # bold text
CYAN   = "\033[36m"  # section divider colour
GREEN  = "\033[32m"  # field label colour
YELLOW = "\033[33m"  # warning / truncation notice
DIM    = "\033[2m"   # subdued metadata text


def _hr(char: str = "─", width: int = 70) -> str:
    """Return a horizontal rule string of *width* repeated *char* characters.

    Args:
        char:  The character to repeat. Defaults to "─".
        width: Total width of the rule. Defaults to 70.

    Returns:
        A string of *width* copies of *char*.
    """
    return char * width


def print_summaries(summaries: list[dict[str, Any]]) -> None:
    """Print all summaries to stdout with a header and footer.

    Args:
        summaries: List of summary dicts as returned by summarise_report().
                   Each dict must contain at minimum: title, filename,
                   overview, key_points, conclusion, word_count, truncated.
    """
    total = len(summaries)
    print(f"\n{BOLD}{_hr('═')}{RESET}")
    print(f"{BOLD}  briefr  ·  REPORT SUMMARIES  ({total} report{'s' if total != 1 else ''}){RESET}")
    print(f"{BOLD}{_hr('═')}{RESET}\n")

    for i, summary in enumerate(summaries, 1):
        _print_one(i, summary)

    print(f"\n{BOLD}{_hr('═')}{RESET}")
    print(f"{DIM}  Agent complete.  {total} report(s) processed.{RESET}")
    print(f"{BOLD}{_hr('═')}{RESET}\n")


def _print_one(index: int, s: dict[str, Any]) -> None:
    """Print a single summary block to stdout.

    Renders the title, file metadata, overview, key points, and conclusion
    with consistent indentation and ANSI styling.

    Args:
        index: 1-based position of this report in the full list.
        s:     Summary dict for this report.
    """
    # Show a yellow [truncated] badge if the source document was shortened.
    trunc_note = f"  {YELLOW}[truncated]{RESET}" if s.get("truncated") else ""
    words = s.get("word_count", 0)

    # ── Header ────────────────────────────────────────────────────────────────
    print(f"{CYAN}{BOLD}{_hr()}{RESET}")
    print(f"{BOLD}  [{index}] {s['title']}{RESET}")
    print(f"{DIM}      File: {s['filename']}  |  ~{words:,} words{trunc_note}{RESET}")
    print()

    # ── Overview ──────────────────────────────────────────────────────────────
    print(f"{GREEN}{BOLD}  Overview{RESET}")
    for line in _wrap(s.get("overview", ""), indent=4, width=70):
        print(line)
    print()

    # ── Key Points ────────────────────────────────────────────────────────────
    key_points = s.get("key_points", [])
    if key_points:
        print(f"{GREEN}{BOLD}  Key Points{RESET}")
        for point in key_points:
            # First line of each point gets a bullet prefix; continuation
            # lines are indented to align with the text, not the bullet.
            for j, line in enumerate(_wrap(point, indent=6, width=70)):
                prefix = "    •  " if j == 0 else "       "
                print(f"{prefix}{line.lstrip()}")
        print()

    # ── Conclusion ────────────────────────────────────────────────────────────
    conclusion = s.get("conclusion", "")
    if conclusion:
        print(f"{GREEN}{BOLD}  Conclusion{RESET}")
        for line in _wrap(conclusion, indent=4, width=70):
            print(line)
        print()


def _wrap(text: str, indent: int = 0, width: int = 80) -> list[str]:
    """Word-wrap *text* and return a list of indented lines.

    Uses Python's textwrap module to break long text at word boundaries.
    Both the first line and all continuation lines receive the same indent
    so the block appears as a uniform indented paragraph.

    Args:
        text:   The string to wrap. May be empty.
        indent: Number of leading spaces to prepend to every line.
        width:  Maximum total line width including the indent.

    Returns:
        A list of wrapped, indented strings. Returns a list containing a
        single blank indented string if *text* is empty.
    """
    prefix = " " * indent
    return textwrap.wrap(
        text,
        width=width - indent,
        initial_indent=prefix,
        subsequent_indent=prefix,
    ) or [prefix]
