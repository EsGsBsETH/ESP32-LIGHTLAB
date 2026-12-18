---
name: youtube-ingestion
description: Ingest YouTube electronics tutorials into sourced, timestamped technical notes. Use when the user supplies video URLs, or when a design needs evidence from a tutorial already in sources/youtube/.
---

# YouTube ingestion

Turn 1–10 tutorial videos into structured notes that a designer can trust
*only as far as the evidence goes*. A tutorial is a secondary source: it shows
what someone built, not what is correct.

## Inputs

| Input | Required | Notes |
|---|---|---|
| Video URLs | yes | One per line, or a file `sources/youtube/videos.txt`. |
| Focus | no | What to look for (e.g. "power injection", "level shifting"). |

## Procedure

1. **Run the pipeline** (milestone 3: `tools/youtube/ingest.py`). Until it
   exists, stop and tell the user; do not "watch" a video from memory or a
   search snippet.
2. The pipeline writes one folder per video ID:
   ```
   sources/youtube/<video_id>/
     metadata.json      title, channel, upload date, duration, URL, retrieval date
     captions.<lang>.vtt  original captions (manual preferred over auto)
     transcript.md      cleaned captions with [hh:mm:ss] timestamps
     frames/            extracted frames, named <hh-mm-ss>.jpg
     notes.md           structured technical notes (below)
   ```
3. **Read the transcript and frames** and fill `notes.md` using the template
   below. Look at frames where the transcript mentions parts, wiring,
   schematics, pin numbers, power supplies or measurements.
4. **Classify every hardware item** found:
   - `IDENTIFIED` — exact part number visible or stated (cite timestamp).
   - `PROBABLE` — family identifiable, exact model not (say why).
   - `UNKNOWN` — cannot be identified; describe what is visible.
5. **Cross-check** any electrical claim (voltage, current, resistor value,
   pin choice) against a datasheet before it leaves this note. Until checked,
   mark it `UNVERIFIED`.
6. Add new open questions to `design/requirements.md` if the video raises
   them (e.g. "tutorial uses 12 V strip — is that wanted?").

## Output: `notes.md` template

```markdown
# <video title>
Source: <URL> · Channel: <channel> · Uploaded: <date> · Retrieved: <date>
Captions: manual | auto-generated | none

## Summary (3–5 lines, what is built and how)

## Hardware observed
| Item | Status | Evidence | Timestamp |
|---|---|---|---|

## Electrical claims
| Claim | Timestamp | Verified against | Status |
|---|---|---|---|

## Wiring / circuit details (with timestamps and frame files)

## Firmware / libraries used (names and versions if shown)

## Safety concerns noticed

## Uncertain or unknown items

## Relevance to ESP32-LIGHTLAB
```

## Validation

- [ ] Every claim and hardware item has `[hh:mm:ss]` and the video URL is in
      the header. A timestamp link is `<URL>&t=<seconds>s`.
- [ ] Every hardware item has a status; nothing is `IDENTIFIED` without
      visible/stated evidence.
- [ ] No electrical value is copied into a design from this note unless its
      status is `VERIFIED` with a datasheet reference.
- [ ] Auto-generated captions are flagged; part numbers heard in auto captions
      are `PROBABLE` at best.
- [ ] Nothing in the notes says or implies the tutorial's circuit is safe.

## Do not

- Do not summarise a video you have not ingested.
- Do not download or commit full video files (frames only; see `.gitignore`).
- Do not treat view counts or popularity as evidence of correctness.
