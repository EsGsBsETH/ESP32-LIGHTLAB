---
name: firmware-development
description: Develop and build ESP32 firmware in the PlatformIO project, with pins taken only from the pin map and safety limits (brightness/current caps) enforced in code. Use for any firmware change, library choice or build question.
---

# Firmware development

## Inputs

| Input | Required | Notes |
|---|---|---|
| `design/pin-map.md` | for hardware pins | Without it, only board-independent code. |
| `design/led-spec.md` | for LED output | Protocol, count, colour order. |
| Safety limits | if defined | Brightness/current caps from `electrical-design`. |
| Feature request | yes | From requirements F-01..F-04. |

## Procedure

1. **Decide the firmware path** with the owner (requirement F-02): existing
   firmware such as WLED, or custom. Record the decision in an ADR. If an
   existing firmware is chosen, this skill covers its configuration files
   instead of source code.
2. **Project layout** (milestone 5): `firmware/platformio.ini`,
   `firmware/src/`, `firmware/include/config.h` (all pins and limits),
   `firmware/test/`. Pin libraries and platform to exact versions in
   `platformio.ini`; record why each library was chosen.
3. **Pins and limits come from one header**: `include/config.h` mirrors
   `design/pin-map.md` and the safety limits, with a comment naming the
   source document and its revision. No other file hard-codes a GPIO number.
4. **Safety behaviour in code**:
   - Brightness/current cap applied in the output path, not only in the UI.
   - Safe state at boot and on errors (LEDs off or dim), before Wi-Fi starts.
   - Watchdog enabled; no blocking loops in the LED refresh path.
5. **Build and test**: `pio run` must succeed. Unit tests for pure logic
   (`pio test -e native` where practical). Wokwi simulation for behaviour
   (see `simulation/`).
6. **Report honestly**: "compiles", "unit tests pass", "simulated in Wokwi".
   Never "works on the hardware" unless the owner reports it.

## Outputs

- Source and config changes in `firmware/`.
- `firmware/CHANGELOG.md` entry: what changed, pin/limit changes, build
  status, simulation status.

## Validation

- [ ] `pio run` succeeds; output (flash/RAM use) recorded.
- [ ] `config.h` matches `design/pin-map.md` exactly (checked by script in
      milestone 6).
- [ ] Brightness/current cap is enforced on every code path that writes LEDs.
- [ ] Boot state is safe; tested in simulation, labelled as such.
- [ ] Library and platform versions pinned.
- [ ] No secrets (Wi-Fi passwords) committed; use a git-ignored
      `secrets.h` with a committed `secrets.example.h`.
