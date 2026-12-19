#!/usr/bin/env python3
"""Ingest YouTube tutorials into sources/youtube/<video_id>/.

For each URL this writes:
  metadata.json    trimmed metadata (title, channel, dates, duration, chapters, description)
  captions.<lang>.vtt  the caption track used (manual preferred over auto-generated)
  transcript.md    de-duplicated captions with clickable timestamps
  findings.json    hardware/claim candidates found in captions and description
  frames/          stills at hardware mentions, chapters and scene changes
  notes.md         structured note skeleton (see the youtube-ingestion skill)

The video file itself is downloaded only to a temporary folder for frame
extraction and deleted afterwards.

Usage:
  python tools/youtube/ingest.py URL [URL ...]
  python tools/youtube/ingest.py --file sources/youtube/videos.txt
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import shutil
import subprocess
import sys
import tempfile
import time
from dataclasses import asdict
from pathlib import Path
from typing import Callable, Sequence
from urllib.parse import parse_qs, urlparse

sys.path.insert(0, str(Path(__file__).resolve().parent))

import captions  # noqa: E402
import frames as frames_mod  # noqa: E402
import hardware  # noqa: E402
import notes  # noqa: E402

Runner = Callable[[Sequence[str]], subprocess.CompletedProcess]
REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_OUT = REPO_ROOT / "sources" / "youtube"
KEEP_META = ("id", "title", "channel", "channel_url", "uploader", "upload_date",
             "duration", "language", "description", "chapters", "tags")


class IngestError(Exception):
    pass


def video_id(url: str) -> str:
    """Extract the 11-character video ID from common YouTube URL forms."""
    p = urlparse(url.strip())
    host = (p.hostname or "").lower().removeprefix("www.").removeprefix("m.")
    vid = None
    if host == "youtu.be":
        vid = p.path.lstrip("/").split("/")[0]
    elif host in ("youtube.com", "music.youtube.com", "youtube-nocookie.com"):
        if p.path == "/watch":
            vid = (parse_qs(p.query).get("v") or [None])[0]
        else:
            segs = [s for s in p.path.split("/") if s]
            if len(segs) >= 2 and segs[0] in ("shorts", "embed", "live", "v"):
                vid = segs[1]
    if not vid or len(vid) != 11 or not all(c.isalnum() or c in "-_" for c in vid):
        raise IngestError(f"not a recognised YouTube video URL: {url}")
    return vid


def canonical_url(vid: str) -> str:
    return f"https://www.youtube.com/watch?v={vid}"


def read_url_file(path: Path) -> list[str]:
    lines = path.read_text(encoding="utf-8").splitlines()
    return [ln.strip() for ln in lines if ln.strip() and not ln.strip().startswith("#")]


def default_runner(cmd: Sequence[str]) -> subprocess.CompletedProcess:
    return subprocess.run(list(cmd), capture_output=True, text=True, check=False)


def ytdlp_base(js_runtimes: str | None) -> list[str]:
    """yt-dlp command prefix. YouTube answers caption requests with HTTP 429 when
    yt-dlp has no JavaScript runtime; --js-runtimes picks one (e.g. "node")."""
    return ["yt-dlp", "--no-playlist"] + (["--js-runtimes", js_runtimes] if js_runtimes else [])


def fetch_metadata(url: str, work: Path, run: Runner, js_runtimes: str | None = None) -> dict:
    """Metadata only. Captions are fetched separately, one track, so a caption
    rate limit (HTTP 429) cannot cost us the metadata."""
    cmd = [*ytdlp_base(js_runtimes), "--skip-download", "--write-info-json",
           "-o", str(work / "%(id)s.%(ext)s"), url]
    result = run(cmd)
    infos = list(work.glob("*.info.json"))
    if not infos:
        raise IngestError(f"yt-dlp produced no metadata: {_err(result, js_runtimes)}")
    return json.loads(infos[0].read_text(encoding="utf-8"))


def _err(result: subprocess.CompletedProcess, js_runtimes: str | None) -> str:
    err = (result.stderr or "").strip()[-600:]
    if "429" in err and not js_runtimes:
        err += " | hint: retry with --js-runtimes node (or install Deno)"
    return err


def choose_caption_track(info: dict, prefer: Sequence[str] = ("en", "de")) -> tuple[str, str] | None:
    """Pick ONE caption track: (lang, "manual" | "auto"), or None.

    Manual captions win. Among auto captions only the original-language track
    is used, never YouTube's machine translations of it."""
    orig = (info.get("language") or "").split("-")[0].lower()
    manual = [k for k in (info.get("subtitles") or {}) if k != "live_chat"]
    auto = list((info.get("automatic_captions") or {}).keys())

    def pref_rank(lang: str) -> tuple:
        base = lang.split("-")[0].lower()
        return (0 if orig and base == orig else 1,
                prefer.index(base) if base in prefer else len(prefer), lang)

    if manual:
        return sorted(manual, key=pref_rank)[0], "manual"
    originals = [k for k in auto if k.endswith("-orig")]
    if not originals and orig:
        originals = [k for k in auto if k.lower() == orig]
    if originals:
        return sorted(originals, key=pref_rank)[0], "auto"
    candidates = [k for k in auto if k.split("-")[0].lower() in prefer]
    if candidates:  # language unknown: fall back to a preferred language
        return sorted(candidates, key=pref_rank)[0], "auto"
    return None


def download_caption(url: str, work: Path, lang: str, kind: str, run: Runner,
                     js_runtimes: str | None = None) -> tuple[Path | None, str | None]:
    cmd = [*ytdlp_base(js_runtimes), "--skip-download",
           "--write-subs" if kind == "manual" else "--write-auto-subs",
           "--sub-langs", f"^{re.escape(lang)}$", "--sub-format", "vtt/best", "--convert-subs", "vtt",
           "-o", str(work / "%(id)s.%(ext)s"), url]
    result = run(cmd)
    files = [f for f in work.glob("*.vtt") if f.name.endswith(f".{lang}.vtt")]
    if files:
        return files[0], None
    return None, f"caption download failed: {_err(result, js_runtimes)}"


def download_video(url: str, work: Path, run: Runner, js_runtimes: str | None = None) -> Path | None:
    cmd = [
        *ytdlp_base(js_runtimes), "-f", "bv*[height<=720]/b[height<=720]/bv*/b",
        "-o", str(work / "video.%(ext)s"), url,
    ]
    run(cmd)
    vids = [p for p in work.glob("video.*") if not p.name.endswith(".part")]
    return vids[0] if vids else None


def ingest_one(
    url: str, out_root: Path, *, caption_langs: Sequence[str] = ("en", "de"),
    max_frames: int = 40, with_frames: bool = True, run: Runner = default_runner,
    today: str | None = None, js_runtimes: str | None = None,
) -> dict:
    vid = video_id(url)
    curl = canonical_url(vid)
    dest = out_root / vid
    with tempfile.TemporaryDirectory(prefix=f"yt-{vid}-") as tmp:
        work = Path(tmp)
        info = fetch_metadata(curl, work, run, js_runtimes)
        dest.mkdir(parents=True, exist_ok=True)
        meta = {k: info.get(k) for k in KEEP_META}
        meta.update(
            id=vid, url=curl, source_url_as_given=url,
            retrieved=today or dt.date.today().isoformat(),
            manual_caption_langs=sorted((info.get("subtitles") or {}).keys()),
            auto_caption_available=bool(info.get("automatic_captions")),
        )
        if meta.get("upload_date") and len(meta["upload_date"]) == 8:
            d = meta["upload_date"]
            meta["upload_date"] = f"{d[:4]}-{d[4:6]}-{d[6:]}"

        track = choose_caption_track(info, caption_langs)
        cap_file, cap_info = None, {"kind": "none"}
        if track:
            cap_file, cap_error = download_caption(curl, work, track[0], track[1], run, js_runtimes)
            cap_info = {"kind": track[1], "lang": track[0]} if cap_file else {
                "kind": "none", "error": cap_error, "available": f"{track[1]}:{track[0]}"}
        segments: list[captions.Segment] = []
        for old in dest.glob("captions.*.vtt"):
            old.unlink()
        if cap_file:
            text = cap_file.read_text(encoding="utf-8", errors="replace")
            segments = captions.parse_vtt(text)
            (dest / f"captions.{cap_info['lang']}.vtt").write_text(text, encoding="utf-8")
        meta["captions_used"] = cap_info

        desc_seg = captions.Segment(notes.DESCRIPTION, notes.DESCRIPTION, meta.get("description") or "")
        findings = hardware.scan(segments) + hardware.scan([desc_seg] if desc_seg.text else [])

        frame_names: list[str] = []
        frame_error = None
        if with_frames and max_frames > 0:
            try:
                video = download_video(curl, work, run, js_runtimes)
                if video is None:
                    raise IngestError("video download for frame extraction failed")
                scenes = frames_mod.detect_scenes(video, run=run)
                chapters = [float(c.get("start_time", 0)) for c in (meta.get("chapters") or [])]
                times = frames_mod.choose_times(
                    [chapters, hardware.hardware_timestamps(findings), scenes],
                    duration=meta.get("duration"), max_frames=max_frames,
                )
                frame_dir = dest / "frames"
                if frame_dir.exists():
                    shutil.rmtree(frame_dir)
                written = frames_mod.extract_frames(video, times, frame_dir, run=run)
                frame_names = [p.name for p in written]
            except (IngestError, RuntimeError) as exc:
                frame_error = str(exc)
        meta["frames"] = {"count": len(frame_names), "error": frame_error}

    (dest / "metadata.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (dest / "transcript.md").write_text(
        f"# Transcript — {meta.get('title') or vid}\n\nSource: {curl} · Captions: "
        f"{cap_info.get('kind')} {cap_info.get('lang', '')}\n\n"
        + (captions.transcript_markdown(segments, curl) or "No captions available.\n"),
        encoding="utf-8",
    )
    (dest / "findings.json").write_text(
        json.dumps([asdict(f) for f in findings], indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    note_text = notes.render(meta, findings, frame_names, cap_info)
    note_path = dest / "notes.md"
    if note_path.exists() and notes.AUTO_MARKER not in note_path.read_text(encoding="utf-8"):
        note_path = dest / "notes.auto.md"  # never overwrite a reviewed note
    note_path.write_text(note_text, encoding="utf-8")

    return {
        "id": vid, "url": curl, "title": meta.get("title"), "status": "ingested",
        "captions": cap_info, "segments": len(segments), "findings": len(findings),
        "frames": len(frame_names), "frame_error": frame_error, "notes": note_path.name,
        "retrieved": meta["retrieved"],
    }


def update_index(out_root: Path, results: list[dict]) -> None:
    index_path = out_root / "index.json"
    index = json.loads(index_path.read_text(encoding="utf-8")) if index_path.exists() else {}
    for r in results:
        index[r["id"]] = r
    index_path.write_text(json.dumps(dict(sorted(index.items())), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def check_tools() -> list[str]:
    return [t for t in ("yt-dlp", "ffmpeg", "ffprobe") if shutil.which(t) is None]


def main(argv: Sequence[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("urls", nargs="*", help="YouTube video URLs")
    ap.add_argument("--file", type=Path, help="text file with one URL per line (# comments allowed)")
    ap.add_argument("--out", type=Path, default=DEFAULT_OUT, help="output root (default: sources/youtube)")
    ap.add_argument("--caption-langs", default="en,de",
                    help="preferred caption languages, in order (default: en,de)")
    ap.add_argument("--max-frames", type=int, default=40)
    ap.add_argument("--no-frames", action="store_true", help="skip video download and frame extraction")
    ap.add_argument("--pause", type=float, default=5.0,
                    help="seconds to wait between videos, to avoid YouTube rate limits (default 5)")
    ap.add_argument("--js-runtimes", help='passed to yt-dlp, e.g. "node" when Deno is not installed')
    args = ap.parse_args(argv)

    urls = list(args.urls) + (read_url_file(args.file) if args.file else [])
    if not urls:
        ap.error("give at least one URL or --file")
    missing = check_tools()
    if args.no_frames:
        missing = [t for t in missing if t == "yt-dlp"]
    if missing:
        print(f"missing tools on PATH: {', '.join(missing)}", file=sys.stderr)
        return 2

    results, failed = [], 0
    for n, url in enumerate(urls):
        if n and args.pause > 0:
            time.sleep(args.pause)
        try:
            r = ingest_one(url, args.out, caption_langs=tuple(args.caption_langs.split(",")),
                           max_frames=args.max_frames, with_frames=not args.no_frames,
                           js_runtimes=args.js_runtimes)
            print(f"ok   {r['id']}  captions={r['captions'].get('kind')}"
                  + (f" ({r['captions']['error'][:80]})" if r["captions"].get("error") else "") + "  "
                  f"findings={r['findings']}  frames={r['frames']}"
                  + (f"  frame_error={r['frame_error']}" if r["frame_error"] else ""))
        except IngestError as exc:
            failed += 1
            try:
                vid = video_id(url)
            except IngestError:
                vid = url
            r = {"id": vid, "url": url, "status": "failed", "error": str(exc)}
            print(f"FAIL {vid}  {exc}", file=sys.stderr)
        results.append(r)
    args.out.mkdir(parents=True, exist_ok=True)
    update_index(args.out, results)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
