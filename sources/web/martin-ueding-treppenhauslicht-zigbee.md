# Treppenhauslicht nachts abschalten: Zigbee-Relais im Bewegungsmelder

Source: https://martin-ueding.de/posts/treppenhauslicht-nachts-abschalten-zigbee-relais-im-bewegungsmelder/
Author: Martin Ueding · Published: 2026-12-13 (as stated on the page) · Retrieved: 2026-12-19
Language: German · Extraction: automated page summary, model names quoted as
given on the page. Re-check the page before relying on any detail.

**Status: REFERENCE ONLY. Not an ESP32 or LED project.**

## What it is
A stairwell light, switched by an existing mains-powered motion detector, is
disabled at night by a Zigbee relay module installed inside the detector's
housing and controlled from a Home Assistant schedule.

## Hardware named on the page
| Item | Role | Status |
|---|---|---|
| Sonoff Dongle Plus MG24 | Zigbee coordinator (author reports Dongle Lite MG21 did not work) | stated by author |
| Sonoff ZBMINIR2 | Zigbee relay module in the detector housing, switching its supply | stated by author |
| Sonoff SenseGuard | battery motion sensor | stated by author |
| Sonoff iPlug | Zigbee plug, considered alternative | stated by author |
| Innr E27 bulbs | Zigbee routers | no model number given |
| Mini PC, Fedora Server, Home Assistant in rootless Podman | automation server | no model given |

## Relevant ideas for ESP32-LIGHTLAB
- Control pattern: Home Assistant **schedule helper + automation** switching a
  light by time of day. The same pattern applies to an ESP32/WLED light
  (see the WLED notes) without any mains work.
- Shows that the "smart" part can sit outside the light itself.

## Safety flags
- The build involves **230 V AC mains wiring inside an installed detector**.
  This is out of scope for Claude-designed circuits (CLAUDE.md rule 6). The
  page itself gives no isolation or verification procedure. Nothing from
  this page's wiring is to be reused in this project's designs.
