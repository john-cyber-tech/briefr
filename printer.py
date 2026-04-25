"""
printer.py — Pretty-print summaries to the terminal.
"""

from typing import Any

# ANSI colour codes (gracefully ignored on terminals that don't support them)
RESET  = "\033[0m"
BOLD   = "\033[1m"
CYAN   = "\033[36m"
GREEN  = "\033[32m"
YELLOW = "\033[33m"
DIM    = "\033[2m"


def _hr(char: str = "─", width: int = 70) -> str:
    return char * width


def print_summaries(summaries: list[dict[str, Any]]) -> None:
    total = len(summaries)
    print(f"\n{BOLD}{_hr('═')}{RESET}")
    print(f"{BOLD}  briefr  ·  REPORT SUMMARIES  ({total} report{'s' if total != 1 else ''}){RESET}")
    print(f"{BOLD}{_hr('═')}{RESET}\n")

    for i, s in enumerate(summaries, 1):
        _print_one(i, s)

    print(f"\n{BOLD}{_hr('═')}{RESET}")
    print(f"{DIM}  Agent complete.  {total} report(s) processed.{RESET}")
    print(f"{BOLD}{_hr('═')}{RESET}\n")


def _print_one(index: int, s: dict[str, Any]) -> None:
    trunc_note = f"  {YELLOW}[truncated]{RESET}" if s.get("truncated") else ""
    words = s.get("word_count", 0)

    print(f"{CYAN}{BOLD}{'─' * 70}{RESET}")
    print(f"{BOLD}  [{index}] {s['title']}{RESET}")
    print(f"{DIM}      File: {s['filename']}  |  ~{words:,} words{trunc_note}{RESET}")
    print()

    print(f"{GREEN}{BOLD}  Overview{RESET}")
    for line in _wrap(s.get("overview", ""), indent=4, width=70):
        print(line)
    print()

    key_points = s.get("key_points", [])
    if key_points:
        print(f"{GREEN}{BOLD}  Key Points{RESET}")
        for point in key_points:
            for j, line in enumerate(_wrap(point, indent=6, width=70)):
                prefix = "    •  " if j == 0 else "       "
                print(f"{prefix}{line.lstrip()}")
        print()

    conclusion = s.get("conclusion", "")
    if conclusion:
        print(f"{GREEN}{BOLD}  Conclusion{RESET}")
        for line in _wrap(conclusion, indent=4, width=70):
            print(line)
        print()


def _wrap(text: str, indent: int = 0, width: int = 80) -> list[str]:
    """Naïve word-wrap returning indented lines."""
    import textwrap
    prefix = " " * indent
    return textwrap.wrap(text, width=width - indent, initial_indent=prefix,
                         subsequent_indent=prefix) or [prefix]
