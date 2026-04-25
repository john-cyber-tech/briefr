"""
summariser.py — Summarise a document using the Anthropic Claude API.

Sends the document text to Claude with a structured system prompt that
instructs the model to return a strict JSON summary. The summary is parsed
and returned as a Python dict.

Expected summary structure returned by Claude:
    {
        "title":       str   – short descriptive title (max 10 words)
        "overview":    str   – executive summary (2-3 sentences)
        "key_points":  list[str]  – 3-6 bullet points
        "conclusion":  str   – closing insight or recommendation (1-2 sentences)
    }

The dict returned by summarise_report() extends this with metadata:
    {
        "filename":    str   – original filename
        "title":       str
        "overview":    str
        "key_points":  list[str]
        "conclusion":  str
        "word_count":  int   – approximate word count of the source text
        "truncated":   bool  – True if the source text was truncated before sending
    }
"""

import json
import os

import anthropic


# System prompt that instructs Claude to return a structured JSON summary.
# The prompt is intentionally strict to minimise post-processing effort.
_SYSTEM = """
You are a professional report analyst. Given a document, you extract a concise
structured summary in strict JSON format with these exact keys:

{
  "title":       "<short descriptive title (max 10 words)>",
  "overview":    "<executive summary in 2-3 sentences>",
  "key_points":  ["<point 1>", "<point 2>", ...],   // 3 to 6 items
  "conclusion":  "<closing insight or recommendation in 1-2 sentences>"
}

Rules:
- Return ONLY the JSON object — no markdown fences, no extra text.
- key_points must be a JSON array of strings (not a numbered list).
- Be factual, concise, and business-appropriate.
- If the document is very short or unclear, do your best with the available content.
""".strip()


def summarise_report(
    filename: str,
    text: str,
    *,
    model: str = "claude-sonnet-4-5",
    max_chars: int = 80_000,
) -> dict:
    """Summarise a document using Claude and return a structured dict.

    Sends the document text to the Claude API and parses the JSON response
    into a summary dict. If Claude wraps its output in markdown code fences
    (despite instructions), the fences are stripped before parsing. If JSON
    parsing still fails, a graceful fallback wraps the raw response so the
    pipeline can continue.

    Args:
        filename:   Original filename, included in the prompt for context.
        text:       Full plain-text content of the document.
        model:      Claude model identifier (keyword-only).
        max_chars:  Maximum characters to send to the API. Documents longer
                    than this are truncated with a notice appended.
                    Defaults to 80,000 chars (~20,000 tokens).

    Returns:
        A dict with keys: filename, title, overview, key_points, conclusion,
        word_count, truncated.

    Raises:
        RuntimeError: If ANTHROPIC_API_KEY is not set in the environment.
    """
    # Truncate very large documents to stay within token limits.
    truncated = len(text) > max_chars
    body = text[:max_chars]
    if truncated:
        body += "\n\n[… document truncated for summarisation …]"

    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        raise RuntimeError(
            "ANTHROPIC_API_KEY environment variable is not set.\n"
            "Export it before running the agent:\n"
            "    export ANTHROPIC_API_KEY='sk-ant-…'"
        )

    client = anthropic.Anthropic(api_key=api_key)

    message = client.messages.create(
        model=model,
        max_tokens=1024,
        system=_SYSTEM,
        messages=[
            {
                "role": "user",
                "content": f"Filename: {filename}\n\n---\n\n{body}",
            }
        ],
    )

    raw = message.content[0].text.strip()

    # Strip markdown code fences if the model wrapped the JSON despite
    # being instructed not to (e.g. ```json ... ```).
    if raw.startswith("```"):
        raw = raw.split("\n", 1)[-1]   # remove the opening fence line
        raw = raw.rsplit("```", 1)[0].strip()  # remove the closing fence

    try:
        data = json.loads(raw)
    except json.JSONDecodeError:
        # Graceful fallback: wrap the raw response so the pipeline continues
        # rather than crashing. The title will fall back to the filename.
        data = {
            "title": filename,
            "overview": raw[:500],
            "key_points": [],
            "conclusion": "",
        }

    # Approximate word count from the original (un-truncated) text.
    word_count = len(text.split())

    return {
        "filename":   filename,
        "title":      data.get("title", filename),
        "overview":   data.get("overview", ""),
        "key_points": data.get("key_points", []),
        "conclusion": data.get("conclusion", ""),
        "word_count": word_count,
        "truncated":  truncated,
    }
