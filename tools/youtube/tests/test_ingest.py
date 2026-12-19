import json
import shutil
import subprocess
from pathlib import Path

import pytest

import ingest
import notes
from ingest import IngestError, canonical_url, ingest_one, main, video_id

VID = "ulNlJqxUN0s"

INFO = {
    "id": VID,
    "title": "ESP32 LED strip tutorial",
    "channel": "Some Channel",
    "upload_date": "20240131",
    "duration": 12,
    "language": "en",
    "description": "Parts: WS2812B strip https://amzn.to/abc123 and a 5V 10A PSU.",
    "chapters": [{"start_time": 0, "title": "Intro"}, {"start_time": 6, "title": "Wiring"}],
    "subtitles": {"en": [{}]},
    "automatic_captions": {"en": [{}], "de": [{}]},
    "formats": ["(large, should not be copied)"],
}

MANUAL = "WEBVTT\n\n00:00:02.000 --> 00:00:04.000\nConnect the ESP32 to 5V.\n"
AUTO = "WEBVTT\n\n00:00:02.000 --> 00:00:04.000\nconnect the esp 32\n"


def _out_template(cmd):
    return Path(cmd[cmd.index("-o") + 1])


class FakeRunner:
    """Simulates yt-dlp; passes ffmpeg through to the real binary."""

    def __init__(self, info=INFO, subs=None, video=None, fail_meta=False, fail_subs=False):
        self.info = info
        self.subs = {"en": MANUAL, "de": AUTO} if subs is None else subs
        self.video = video
        self.fail_meta = fail_meta
        self.fail_subs = fail_subs
        self.calls = []

    def __call__(self, cmd):
        self.calls.append(list(cmd))
        if cmd[0] == "yt-dlp" and "--write-info-json" in cmd:
            if self.fail_meta:
                return subprocess.CompletedProcess(cmd, 1, "", "ERROR: Video unavailable")
            work = _out_template(cmd).parent
            (work / f"{self.info['id']}.info.json").write_text(json.dumps(self.info))
            return subprocess.CompletedProcess(cmd, 0, "", "")
        if cmd[0] == "yt-dlp" and "--skip-download" in cmd:  # one caption track
            lang = cmd[cmd.index("--sub-langs") + 1].strip("^$").replace("\\", "")
            if self.fail_subs or lang not in self.subs:
                return subprocess.CompletedProcess(cmd, 1, "", "ERROR: HTTP Error 429: Too Many Requests")
            work = _out_template(cmd).parent
            (work / f"{self.info['id']}.{lang}.vtt").write_text(self.subs[lang])
            return subprocess.CompletedProcess(cmd, 0, "", "")
        if cmd[0] == "yt-dlp":
            if self.video:
                shutil.copy(self.video, _out_template(cmd).parent / "video.mp4")
                return subprocess.CompletedProcess(cmd, 0, "", "")
            return subprocess.CompletedProcess(cmd, 1, "", "ERROR: download failed")
        return subprocess.run(list(cmd), capture_output=True, text=True)


@pytest.mark.parametrize("url", [
    "https://youtu.be/ulNlJqxUN0s?is=DHEcrJeXqLC9Msta",
    "https://www.youtube.com/watch?v=ulNlJqxUN0s&t=30s",
    "https://m.youtube.com/watch?v=ulNlJqxUN0s",
    "https://youtube.com/shorts/ulNlJqxUN0s",
    "https://www.youtube.com/embed/ulNlJqxUN0s",
])
def test_video_id_forms(url):
    assert video_id(url) == VID


def test_video_id_with_leading_dash():
    assert video_id("https://youtu.be/-pgU5KXqh7w?is=fv7ZJZigMMRLC-eT") == "-pgU5KXqh7w"


@pytest.mark.parametrize("url", ["https://example.com/watch?v=ulNlJqxUN0s",
                                 "https://youtu.be/short", "not a url"])
def test_video_id_rejects(url):
    with pytest.raises(IngestError):
        video_id(url)


def test_ingest_without_frames(tmp_path):
    run = FakeRunner()
    r = ingest_one(f"https://youtu.be/{VID}?is=x", tmp_path, with_frames=False, run=run, today="2026-12-19")
    d = tmp_path / VID
    meta = json.loads((d / "metadata.json").read_text())
    assert meta["url"] == canonical_url(VID)
    assert meta["upload_date"] == "2024-01-31"
    assert meta["retrieved"] == "2026-12-19"
    assert "formats" not in meta
    # Manual English captions preferred over auto German.
    assert meta["captions_used"] == {"kind": "manual", "lang": "en"}
    assert (d / "captions.en.vtt").exists() and not (d / "captions.de.vtt").exists()
    transcript = (d / "transcript.md").read_text()
    assert f"[00:00:02]({canonical_url(VID)}&t=2s) Connect the ESP32 to 5V." in transcript
    findings = json.loads((d / "findings.json").read_text())
    assert any(f["text"] == "WS2812B" and f["start"] == notes.DESCRIPTION for f in findings)
    note = (d / "notes.md").read_text()
    assert "AUTO-EXTRACTED, NOT REVIEWED" in note
    assert "https://amzn.to/abc123" in note
    assert "IDENTIFIED |" not in note
    assert r["status"] == "ingested" and r["frames"] == 0
    # Only canonical URL is passed to yt-dlp (tracking params dropped).
    assert run.calls[0][-1] == canonical_url(VID)


def test_auto_captions_used_when_no_manual(tmp_path):
    info = dict(INFO, subtitles={})
    ingest_one(VID and f"https://youtu.be/{VID}", tmp_path, with_frames=False,
               run=FakeRunner(info=info, subs={"en": AUTO}))
    note = (tmp_path / VID / "notes.md").read_text()
    assert "auto-generated" in note
    assert json.loads((tmp_path / VID / "metadata.json").read_text())["captions_used"]["kind"] == "auto"


def test_no_captions(tmp_path):
    info = dict(INFO, subtitles={}, automatic_captions={})
    r = ingest_one(f"https://youtu.be/{VID}", tmp_path, with_frames=False, run=FakeRunner(info=info, subs={}))
    assert r["captions"] == {"kind": "none"}
    assert "No captions available." in (tmp_path / VID / "transcript.md").read_text()


def test_reviewed_notes_are_never_overwritten(tmp_path):
    d = tmp_path / VID
    d.mkdir()
    (d / "notes.md").write_text("# reviewed by a human\n")
    r = ingest_one(f"https://youtu.be/{VID}", tmp_path, with_frames=False, run=FakeRunner())
    assert (d / "notes.md").read_text() == "# reviewed by a human\n"
    assert (d / "notes.auto.md").exists() and r["notes"] == "notes.auto.md"


def test_frame_download_failure_is_recorded_not_fatal(tmp_path):
    r = ingest_one(f"https://youtu.be/{VID}", tmp_path, run=FakeRunner(video=None))
    assert r["frames"] == 0 and "download" in r["frame_error"]


@pytest.mark.skipif(shutil.which("ffmpeg") is None, reason="ffmpeg not installed")
def test_end_to_end_with_real_ffmpeg(tmp_path):
    video = tmp_path / "src.mp4"
    cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y"]
    for c in ("black", "gray", "white"):
        cmd += ["-f", "lavfi", "-i", f"color=c={c}:s=320x240:d=4:r=10"]
    cmd += ["-filter_complex", "[0][1][2]concat=n=3:v=1:a=0", "-pix_fmt", "yuv420p", str(video)]
    subprocess.run(cmd, check=True)
    out = tmp_path / "out"
    r = ingest_one(f"https://youtu.be/{VID}", out, run=FakeRunner(video=video), max_frames=10)
    frames = sorted(p.name for p in (out / VID / "frames").iterdir())
    assert frames and all(f.endswith(".jpg") for f in frames)
    assert r["frames"] == len(frames) and r["frame_error"] is None
    note = (out / VID / "notes.md").read_text()
    assert all(f"frames/{f}" in note for f in frames)
    # The video itself is not kept.
    assert not list((out / VID).rglob("*.mp4"))


def test_main_index_and_exit_code(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(ingest, "check_tools", lambda: [])
    good = FakeRunner()
    bad = FakeRunner(fail_meta=True)
    runners = iter([good, bad])

    real = ingest.ingest_one

    def fake_ingest(url, out, **kw):
        return real(url, out, run=next(runners), **{k: v for k, v in kw.items() if k != "run"})

    monkeypatch.setattr(ingest, "ingest_one", fake_ingest)
    urls = tmp_path / "videos.txt"
    urls.write_text(f"# my list\nhttps://youtu.be/{VID}\n\nhttps://youtu.be/6AtTGjd1bj4\n")
    code = main(["--file", str(urls), "--out", str(tmp_path / "out"), "--no-frames", "--pause", "0"])
    assert code == 1
    index = json.loads((tmp_path / "out" / "index.json").read_text())
    assert index[VID]["status"] == "ingested"
    assert index["6AtTGjd1bj4"]["status"] == "failed"
    assert "Video unavailable" in index["6AtTGjd1bj4"]["error"]
    assert not (tmp_path / "out" / "6AtTGjd1bj4").exists()


def test_js_runtimes_passed_to_every_ytdlp_call(tmp_path):
    run = FakeRunner(video=None)
    ingest_one(f"https://youtu.be/{VID}", tmp_path, run=run, js_runtimes="node")
    ytdlp = [c for c in run.calls if c[0] == "yt-dlp"]
    assert len(ytdlp) == 3  # metadata, one caption track, video
    assert all(c[c.index("--js-runtimes") + 1] == "node" for c in ytdlp)


def test_no_js_runtimes_by_default_and_429_hint(tmp_path):
    class Rate429(FakeRunner):
        def __call__(self, cmd):
            self.calls.append(list(cmd))
            return subprocess.CompletedProcess(cmd, 1, "", "ERROR: HTTP Error 429: Too Many Requests")

    run = Rate429()
    with pytest.raises(IngestError, match="--js-runtimes node"):
        ingest_one(f"https://youtu.be/{VID}", tmp_path, run=run)
    assert "--js-runtimes" not in run.calls[0]


def test_caption_rate_limit_keeps_metadata(tmp_path):
    r = ingest_one(f"https://youtu.be/{VID}", tmp_path, with_frames=False, run=FakeRunner(fail_subs=True))
    d = tmp_path / VID
    assert r["status"] == "ingested" and r["captions"]["kind"] == "none"
    assert "429" in r["captions"]["error"] and r["captions"]["available"] == "manual:en"
    assert json.loads((d / "metadata.json").read_text())["title"] == INFO["title"]
    assert "download failed" in (d / "notes.md").read_text()


def test_only_one_caption_track_requested(tmp_path):
    run = FakeRunner()
    ingest_one(f"https://youtu.be/{VID}", tmp_path, with_frames=False, run=run)
    sub_calls = [c for c in run.calls if "--sub-langs" in c]
    assert len(sub_calls) == 1 and "--write-subs" in sub_calls[0]
    assert sub_calls[0][sub_calls[0].index("--sub-langs") + 1] == "^en$"


@pytest.mark.parametrize("info, expected", [
    ({"language": "de", "subtitles": {"en": [], "de": []}}, ("de", "manual")),
    ({"language": "en", "subtitles": {"live_chat": []},
      "automatic_captions": {"en-orig": [], "en": [], "de": [], "fr": []}}, ("en-orig", "auto")),
    ({"language": "de", "automatic_captions": {"de": [], "en": []}}, ("de", "auto")),
    ({"language": None, "automatic_captions": {"fr": [], "en": []}}, ("en", "auto")),
    ({"language": "ja", "automatic_captions": {"fr": []}}, None),
])
def test_choose_caption_track(info, expected):
    from ingest import choose_caption_track
    assert choose_caption_track(info) == expected


@pytest.mark.skipif(shutil.which("ffmpeg") is None, reason="ffmpeg not installed")
def test_chapters_get_frames_before_hardware_mentions(tmp_path):
    """Regression: with a tight budget, chapter starts must not be crowded out
    by transcript mentions (a schematic chapter was missed in a real run)."""
    video = tmp_path / "src.mp4"
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "lavfi",
                    "-i", "color=c=gray:s=160x120:d=12:r=10", "-pix_fmt", "yuv420p", str(video)], check=True)
    info = dict(INFO, chapters=[{"start_time": 10, "title": "Schematic"}])
    r = ingest_one(f"https://youtu.be/{VID}", tmp_path / "out", run=FakeRunner(info=info, video=video), max_frames=1)
    assert r["frames"] == 1
    assert (tmp_path / "out" / VID / "frames" / "00-00-10.jpg").exists()
