"""
summariser.py — Call the Anthropic API to summarise a report.

Each summary is returned as a dict with these keys:
    filename      : str
    title         : str   – a short descriptive title inferred from the content
    overview      : str   – 2-3 sentence executive summary
    key_points    : list[str]  – 3-6 bullet points
    conclusion    : str   – 1-2 sentence conclusion / recommendation
    word_count    : int   – approximate word count of the original text
"""

import os
import anthropic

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
    """
    Summarise *text* using Claude and return a structured dict.

    max_chars: truncate very large documents before sending to the API
               to stay within token limits (80 000 chars ≈ ~20 000 tokens).
    """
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
    import json
    # Strip markdown code fences if the model wrapped the JSON despite instructions
    if raw.startswith("```"):
        raw = raw.split("\n", 1)[-1]  # remove opening fence line
        raw = raw.rsplit("```", 1)[0].strip()  # remove closing fence
    try:
        data = json.loads(raw)
    except json.JSONDecodeError:
        # Graceful fallback — wrap the raw response
        data = {
            "title": filename,
            "overview": raw[:500],
            "key_points": [],
            "conclusion": "",
        }

    word_count = len(text.split())
    return {
        "filename": filename,
        "title": data.get("title", filename),
        "overview": data.get("overview", ""),
        "key_points": data.get("key_points", []),
        "conclusion": data.get("conclusion", ""),
        "word_count": word_count,
        "truncated": truncated,
    }
