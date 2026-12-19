"""Choose and extract still frames from a video with FFmpeg.

Frames are chosen in priority order:
1. chapter starts (few, and often where a schematic or wiring overview is shown),
2. moments where the transcript mentions a part or an electrical value,
3. scene changes detected by FFmpeg,
4. evenly spaced fill-in frames if the video has none of the above.
Times closer than `min_gap` seconds to an already chosen frame are skipped.
"""

from __future__ import annotations

import re
import subprocess
from pathlib import Path
from typing import Callable, Sequence

Runner = Callable[[Sequence[str]], subprocess.CompletedProcess]

_PTS_RE = re.compile(r"pts_time:(\d+(?:\.\d+)?)")


def default_runner(cmd: Sequence[str]) -> subprocess.CompletedProcess:
    return subprocess.run(list(cmd), capture_output=True, text=True, check=False)


def detect_scenes(video: Path, threshold: float = 0.35, run: Runner = default_runner) -> list[float]:
    """Return scene-change timestamps (seconds) using FFmpeg's scene score."""
    cmd = [
        "ffmpeg", "-hide_banner", "-nostats", "-i", str(video),
        "-vf", f"select='gt(scene,{threshold})',showinfo",
        "-an", "-f", "null", "-",
    ]
    result = run(cmd)
    if result.returncode != 0:
        raise RuntimeError(f"ffmpeg scene detection failed: {result.stderr[-500:]}")
    return [float(t) for t in _PTS_RE.findall(result.stderr)]


def choose_times(
    priority_groups: Sequence[Sequence[float]],
    duration: float | None,
    max_frames: int,
    min_gap: float = 8.0,
    fill_interval: float = 60.0,
) -> list[float]:
    """Merge timestamp groups by priority, enforce spacing and a frame budget."""
    chosen: list[float] = []

    def ok(t: float) -> bool:
        if t < 0 or (duration is not None and t >= duration):
            return False
        return all(abs(t - c) >= min_gap for c in chosen)

    for group in priority_groups:
        for t in sorted(group):
            if len(chosen) >= max_frames:
                return sorted(chosen)
            if ok(t):
                chosen.append(t)
    if not chosen and duration:
        t = min(fill_interval / 2, duration / 2)
        while t < duration and len(chosen) < max_frames:
            chosen.append(t)
            t += fill_interval
    return sorted(chosen)


def frame_name(seconds: float) -> str:
    total = int(seconds)
    return f"{total // 3600:02d}-{total % 3600 // 60:02d}-{total % 60:02d}.jpg"


def extract_frames(
    video: Path, times: Sequence[float], out_dir: Path, width: int = 960,
    run: Runner = default_runner,
) -> list[Path]:
    """Extract one JPEG per timestamp, named hh-mm-ss.jpg."""
    out_dir.mkdir(parents=True, exist_ok=True)
    written: list[Path] = []
    for t in times:
        target = out_dir / frame_name(t)
        cmd = [
            "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
            "-ss", f"{t:.3f}", "-i", str(video),
            "-frames:v", "1", "-vf", f"scale='min({width},iw)':-2", "-q:v", "3",
            str(target),
        ]
        result = run(cmd)
        if result.returncode == 0 and target.exists():
            written.append(target)
    return written
