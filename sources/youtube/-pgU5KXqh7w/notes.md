# WLED & Home Assistant: The Complete Setup & Automation Guide

Source: https://www.youtube.com/watch?v=-pgU5KXqh7w · Channel: ResinChem Tech · Uploaded: 2025-06-28 · Retrieved: 2026-12-19
Language: English · Captions: auto-generated (en-orig) · Duration: 00:20:25

**Status: REVIEWED BY CLAUDE (transcript), 2026-12-19. Frames not yet inspected. Not verified against datasheets.**
Mostly software/integration content. Automatic candidate list: `notes.auto.md`.

## Summary

Assumes a WLED controller is already built (refers to the channel's other build videos). A breadboard ESP32 controller with an optional level shifter drives a short WS2812B 5 V test strip, then a 400-LED serpentine matrix. Explains presets, playlists and segments in WLED, the official Home Assistant WLED integration (discovery, manual add by IP), the entities it creates (main light, per-segment lights, preset/playlist selects, palette, intensity, speed, reverse switches), dashboard cards, and automations: kitchen under-cabinet night-light via a single dim segment after 11 PM, and a stair-light sequence turning segments on 500 ms apart. Ends with WLED's JSON API (`/json/state`) through Home Assistant `rest_command`.

## Hardware observed

| Item | Status | Evidence | Timestamp |
|---|---|---|---|
| Breadboard WLED controller with ESP32 | PROBABLE family; board UNKNOWN | speech | [00:01:16](https://www.youtube.com/watch?v=-pgU5KXqh7w&t=76s) |
| Optional logic level shifter: older I²C-type (bidirectional) vs recommended "quad bus buffer gate" shifter | PROBABLE (part type; exact IC not named in speech) | speech | [00:01:35](https://www.youtube.com/watch?v=-pgU5KXqh7w&t=95s), [00:01:52](https://www.youtube.com/watch?v=-pgU5KXqh7w&t=112s) |
| WS2812B 5 V RGB strip (short test piece) | PROBABLE | speech | [00:02:19](https://www.youtube.com/watch?v=-pgU5KXqh7w&t=139s) |
| 400-LED serpentine matrix (test version of his matrix clock) with secondary controller | UNKNOWN | speech | [00:02:55](https://www.youtube.com/watch?v=-pgU5KXqh7w&t=175s) |
| Stair lighting and kitchen under-cabinet installations (examples) | — | speech | [00:05:38](https://www.youtube.com/watch?v=-pgU5KXqh7w&t=338s) |

## Electrical claims (all UNVERIFIED)

| Claim | Timestamp | Verify against | Status |
|---|---|---|---|
| ESP32 is now recommended over ESP8266 for new WLED builds | [00:01:27](https://www.youtube.com/watch?v=-pgU5KXqh7w&t=87s) | WLED docs | UNVERIFIED |
| Level shifter may be needed when the controller is some distance from the strip | [00:01:35](https://www.youtube.com/watch?v=-pgU5KXqh7w&t=95s) | LED IC datasheet V_IH, signal integrity | UNVERIFIED |
| He no longer recommends I²C-compatible (bidirectional MOSFET) level shifters, but quad bus buffer gate shifters instead (reasoning in another of his videos) | [00:01:52](https://www.youtube.com/watch?v=-pgU5KXqh7w&t=112s) | buffer datasheet (propagation delay, V_IH at 3.3 V) | UNVERIFIED, relevant design input |
| WLED version 0.15 installed with the web installer | [00:02:19](https://www.youtube.com/watch?v=-pgU5KXqh7w&t=139s) | — | as of video date |

## Wiring / circuit details

- Not covered in this video (refers to his build videos). Topology mentioned: ESP32 → optional level shifter → 5 V WS2812B.

## Firmware / libraries used

- WLED 0.15: presets, playlists, segments (start index included, stop index excluded) ([00:03:30](https://www.youtube.com/watch?v=-pgU5KXqh7w&t=210s)–[00:05:00](https://www.youtube.com/watch?v=-pgU5KXqh7w&t=300s), [00:04:45](https://www.youtube.com/watch?v=-pgU5KXqh7w&t=285s)).
- Home Assistant WLED integration: auto-discovery (mDNS), manual add by IP. Entities depend on WLED configuration. Extra light and number/switch entities per segment ([00:06:29](https://www.youtube.com/watch?v=-pgU5KXqh7w&t=389s)–[00:12:30](https://www.youtube.com/watch?v=-pgU5KXqh7w&t=750s)).
- Automations: night-light segment after 11 PM on presence ([00:13:19](https://www.youtube.com/watch?v=-pgU5KXqh7w&t=799s)); stair sequence with 500 ms delays ([00:15:29](https://www.youtube.com/watch?v=-pgU5KXqh7w&t=929s)).
- WLED JSON API: POST to `http://<ip>/json/state` from a Home Assistant `rest_command`; `/json` returns the full state ([00:18:07](https://www.youtube.com/watch?v=-pgU5KXqh7w&t=1087s), [00:18:27](https://www.youtube.com/watch?v=-pgU5KXqh7w&t=1107s)). Consistent with `sources/web/wled-home-automation.md`.

## Safety concerns noticed

- None specific. No electrical build is shown.

## Uncertain or unknown items

- Which buffer IC he recommends (likely a 74-series quad buffer; not named in the transcript). Check his linked video or description.

## Relevance to ESP32-LIGHTLAB

- Best reference for the Home Assistant side (F-05): segments map to separately automatable zones, presets/playlists are exposed, and the JSON API covers edge cases.
- Design input for the hardware-engineer: if a level shifter is used, prefer a unidirectional buffer over I²C-type bidirectional shifters. To be decided from datasheets, not from this video.
