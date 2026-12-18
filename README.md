# ESP32-LIGHTLAB

An AI-assisted engineering workspace for an ESP32-based physical LED
installation: research hardware, analyse tutorials, record exact components,
design circuits and wiring, write firmware and verify electrical compatibility.

**Project state:** milestone 3 (YouTube ingestion). No LED technology, LED
count, panel size or power supply has been chosen. See
[`design/requirements.md`](design/requirements.md) for every open question.

Nothing in this repository has been tested on physical hardware, and no
electrical design is approved unless a human-signed review record in
`verification/reviews/` says so.

## Layout

```
CLAUDE.md            rules for Claude working in this repo
.claude/agents/      six specialist agents (roles)
.claude/skills/      nine task procedures
.claude/hooks/       guardrails (approval protection)     — milestone 6
knowledge/           curated, sourced engineering notes
sources/youtube/     ingested tutorials (tools/youtube/ingest.py)
sources/web/         reference web pages
tools/               project scripts and their tests
sources/amazon/      component database                   — milestone 4
sources/datasheets/  datasheets and extracted notes
design/              requirements, ADRs, circuits, wiring, KiCad
firmware/            PlatformIO project                   — milestone 5
simulation/          Wokwi projects                       — milestone 5
verification/        validators, review templates, records — milestone 6
```

## Milestones

| # | Milestone | Contents |
|---|---|---|
| 1 | Foundation | Structure, CLAUDE.md, ADR-0001, requirements & open questions |
| 2 | Skills & agents | 9 skills, 6 agents (safety-reviewer read-only) |
| 3 | YouTube ingestion | yt-dlp + FFmpeg pipeline, tests |
| 4 | Component database | YAML schema, validator, Amazon research workflow, tests |
| 5 | Tool integration | PlatformIO project, KiCad and Wokwi workflows |
| 6 | Verification | Validation scripts, review templates, approval hook |
