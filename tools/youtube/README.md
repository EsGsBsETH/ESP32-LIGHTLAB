# YouTube ingestion pipeline

Turns tutorial videos into sourced, timestamped material under
`sources/youtube/<video_id>/`. Procedure and review rules: the
`youtube-ingestion` skill.

## Requirements

- Python 3.11+
- `yt-dlp` (`pip install -r tools/youtube/requirements.txt`)
- `ffmpeg` and `ffprobe` on PATH (only needed for frames)

## Run

```bash
python tools/youtube/ingest.py --file sources/youtube/videos.txt
python tools/youtube/ingest.py https://youtu.be/<id>        # single video
python tools/youtube/ingest.py --no-frames --file ...         # captions/metadata only
```

Options: `--out DIR` (default `sources/youtube`), `--caption-langs en,de`
(preference order), `--max-frames 40`, `--pause 5` (seconds between videos),
`--js-runtimes node`.

**JavaScript runtime:** YouTube now requires yt-dlp to solve a JavaScript
challenge. yt-dlp uses Deno automatically if installed; otherwise pass
`--js-runtimes node` (Node.js on PATH). Without either, caption downloads fail
with HTTP 429. `pip install "yt-dlp[default]"` adds the official solver
scripts.

## What it produces

| File | Content |
|---|---|
| `metadata.json` | title, channel, upload date, duration, chapters, description, retrieval date, caption track used |
| `captions.<lang>.vtt` | caption track used (manual preferred over auto-generated) |
| `transcript.md` | de-duplicated captions, each line with a clickable timestamp link |
| `findings.json` | candidate parts (`PROBABLE`), component types (`UNKNOWN`), electrical values (`UNVERIFIED`) |
| `frames/hh-mm-ss.jpg` | stills at hardware mentions, chapter starts and scene changes |
| `notes.md` | note skeleton per the skill template, marked AUTO-EXTRACTED, NOT REVIEWED |
| `../index.json` | one status line per video (ingested / failed + error) |

## Design decisions

- **Candidates, never identifications.** Pattern matching cannot tell a
  WS2812B from a misheard "WS2811". The pipeline never writes `IDENTIFIED`;
  a reviewer upgrades items after checking frames and datasheets.
- **Frames where they matter.** Priority: chapter starts → moments where a part
  or a value is mentioned → FFmpeg scene changes → evenly spaced fallback,
  at least 8 s apart, capped by `--max-frames`.
- **Videos are not stored.** The video is downloaded (≤720p) to a temp folder
  for frame extraction and deleted.
- **Reviewed notes are safe.** If `notes.md` no longer carries the
  auto-generated marker, a re-run writes `notes.auto.md` instead.
- **One caption track, fetched separately.** Metadata is fetched first; then
  exactly one caption track (manual if any, else the original-language
  auto track, never machine translations). A caption rate limit (HTTP 429)
  is recorded in the note and metadata is still saved.
- **One failure doesn't stop the batch.** Failed videos are listed in
  `index.json` with the error; exit code is 1 if any failed.

## Tests

```bash
python -m pytest tools/youtube/tests -q
```

yt-dlp is mocked; FFmpeg tests run against a generated test video and are
skipped if FFmpeg is missing.

## Network notes

Needs access to `www.youtube.com` (metadata, captions) and the
`*.googlevideo.com` video CDN (frames). YouTube may refuse requests from
cloud/datacenter IP addresses ("confirm you're not a bot"); running on a home
machine avoids that. See "JavaScript runtime" above.
