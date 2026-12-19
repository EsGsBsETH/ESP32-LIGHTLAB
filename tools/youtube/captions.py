"""Parse WebVTT captions into timestamped transcript segments.

YouTube auto-generated captions repeat text across overlapping cues
("rolling" captions) and carry inline word-timing tags. This module removes
both so each spoken phrase appears once, at the time it first appeared.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

_TIME = r"(?:(\d+):)?(\d{2}):(\d{2})[.,](\d{3})"
_CUE_RE = re.compile(rf"^{_TIME}\s+-->\s+{_TIME}")
_TAG_RE = re.compile(r"<[^>]+>")


@dataclass(frozen=True)
class Segment:
    start: float  # seconds
    end: float
    text: str


def _to_seconds(h: str | None, m: str, s: str, ms: str) -> float:
    return int(h or 0) * 3600 + int(m) * 60 + int(s) + int(ms) / 1000


def format_timestamp(seconds: float) -> str:
    """Format seconds as hh:mm:ss (truncated, as YouTube links use whole seconds)."""
    total = int(seconds)
    return f"{total // 3600:02d}:{total % 3600 // 60:02d}:{total % 60:02d}"


def parse_vtt(text: str) -> list[Segment]:
    """Return de-duplicated segments from WebVTT text."""
    raw: list[Segment] = []
    lines = text.replace("\r\n", "\n").split("\n")
    i = 0
    while i < len(lines):
        match = _CUE_RE.match(lines[i].strip())
        if not match:
            i += 1
            continue
        g = match.groups()
        start = _to_seconds(*g[0:4])
        end = _to_seconds(*g[4:8])
        i += 1
        body: list[str] = []
        while i < len(lines) and lines[i].strip():
            body.append(_TAG_RE.sub("", lines[i]).strip())
            i += 1
        for line in body:
            if line:
                raw.append(Segment(start, end, _unescape(line)))
    return _dedupe(raw)


def _unescape(s: str) -> str:
    return (
        s.replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">")
        .replace("&nbsp;", " ").replace("&#39;", "'").replace("&quot;", '"')
    )


def _dedupe(segments: list[Segment]) -> list[Segment]:
    """Drop lines already seen in the recent window (rolling auto-captions)."""
    out: list[Segment] = []
    recent: list[str] = []
    for seg in segments:
        key = re.sub(r"\s+", " ", seg.text).strip().lower()
        if not key or key in recent:
            continue
        out.append(seg)
        recent.append(key)
        if len(recent) > 4:
            recent.pop(0)
    return out


def transcript_markdown(segments: list[Segment], url: str) -> str:
    """Render segments as Markdown lines with clickable timestamps."""
    lines = []
    for seg in segments:
        ts = format_timestamp(seg.start)
        lines.append(f"- [{ts}]({timestamp_url(url, seg.start)}) {seg.text}")
    return "\n".join(lines) + ("\n" if lines else "")


def timestamp_url(url: str, seconds: float) -> str:
    sep = "&" if "?" in url else "?"
    return f"{url}{sep}t={int(seconds)}s"
