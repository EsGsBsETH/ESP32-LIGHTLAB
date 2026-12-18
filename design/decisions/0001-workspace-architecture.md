# ADR-0001: Workspace architecture

Date: 2026-12-18 · Status: ACCEPTED (workspace structure only; no hardware decision)

## Context

The workspace must support research (tutorials, product listings, datasheets),
design (circuits, wiring), firmware and verification for an ESP32 LED
installation whose LED technology, size and power supply are not yet chosen.
It is operated by a person with Claude Code, and must stay understandable
without Claude.

## Decisions

1. **Plain files in git, no database server.** All knowledge, component
   records, designs and reviews are Markdown, YAML or JSON. They diff cleanly,
   can be reviewed in a pull request, and need no running service.
2. **One pipeline per source type, all feeding `sources/`.** Tutorials
   (`sources/youtube/`), product listings (`sources/amazon/`) and datasheets
   (`sources/datasheets/`) are kept raw + extracted notes, so every design
   claim can be traced back to an origin with URL and timestamp/page.
3. **Component database = one YAML file per product + JSON Schema.** A
   schema makes "never invent specifications" checkable: every spec field is
   either a value with a source or explicitly `null`. A validator script
   enforces it. No SQL database is needed at this scale (tens of parts).
4. **Skills hold procedures; agents hold roles.** Nine skills
   (`.claude/skills/`) describe *how* a task is done, with inputs, outputs
   and validation. Six agents (`.claude/agents/`) describe *who* does it and
   with which tools. Agents load skills rather than duplicating them.
5. **Separation of design and review.** The `safety-reviewer` agent has
   read-only tools. Review records in `verification/reviews/` use a fixed
   template. The only state machine is
   `DRAFT → READY_FOR_REVIEW → (CHANGES_REQUESTED ↔ READY_FOR_REVIEW) → APPROVED`,
   where `APPROVED` requires a named human reviewer and date. A validation
   script and a hook (milestone 6) refuse any `APPROVED` status that Claude
   writes or that lacks a human sign-off.
6. **Python, standard library first.** Tooling runs on Python 3.11+. External
   programs (yt-dlp, FFmpeg, PlatformIO, KiCad CLI) are called as
   subprocesses, so each can be replaced or upgraded independently.
7. **External tools are integrated by convention, not wrappers.** KiCad,
   PlatformIO and Wokwi keep their native project formats in `design/kicad/`,
   `firmware/` and `simulation/`. We add only scripts that check them
   (ERC/DRC, build, simulation config consistency).

## Consequences

- Anyone can read the full engineering state in a text editor or on GitHub.
- Validation is scriptable and repeatable in CI later.
- Folders that are not yet needed contain only a README describing what will go
  there; tools are added in the milestone that first needs them.
