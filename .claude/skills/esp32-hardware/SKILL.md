---
name: esp32-hardware
description: Identify the exact ESP32 DevKit board and module, and plan GPIO assignments against strapping, flash, input-only and ADC constraints. Use for any pin choice, board identification or ESP32 power question.
---

# ESP32 hardware

The owner's board is "an ESP32 DevKit with an ESP32-WROOM module". DevKit
boards differ (pin count, header order, regulator, USB-UART chip, module
variant), so the exact board must be identified before any pin map or
wiring diagram is drawn.

## Inputs

| Input | Required | Notes |
|---|---|---|
| Board identification | yes | Photo of both sides + module shield text, or exact listing. |
| Peripheral list | for pin plans | LED data/clock lines, buttons, sensors, etc. |

## Procedure

### 1. Identify the board (requirements E-01..E-03)

Record in `knowledge/esp32-board.md`:
- Board name/maker as printed, or `UNKNOWN` (many clones carry no name).
- Module marking, e.g. ESP32-WROOM-32 / -32D / -32E / -32UE, and flash size
  if printed. Do not infer the variant from the board's appearance.
- Header pin count and pin labels in physical order, both sides, read from
  the photo.
- On-board regulator part number (read from the photo) and USB-UART chip.
- Source documents: the module datasheet and, if it is an Espressif board,
  its official user guide/schematic, saved via `datasheet-analysis`.

### 2. Build the constraint table

Before assigning pins, write `knowledge/esp32-gpio-constraints.md` from the
**module datasheet and the ESP32 series datasheet/technical reference**, with
page references. It must cover at least these categories (the categories are
known issues for ESP32-WROOM modules; the exact pins must come from the cited
document, not from this list):
- Pins connected to the module's internal SPI flash (must not be used).
- Strapping pins and their required levels at boot.
- Input-only pins (no output driver, no internal pull-ups).
- ADC2 pins unavailable while Wi-Fi is active.
- Pins used by USB-UART (TX0/RX0) and boot/enable buttons on the board.
- Pins that output signals or PWM at boot.
- RMT, I2S, SPI and LEDC peripheral availability (needed for LED drivers).
- GPIO electrical limits: output voltage (3.3 V logic), source/sink current,
  5 V tolerance (state what the datasheet says; do not assume).

### 3. Assign pins

Create `design/pin-map.md`:

| Function | GPIO | Board label | Direction | Constraint check | Source |
|---|---|---|---|---|---|

Rules:
- Prefer pins with no boot, flash, strapping or ADC2 conflicts for LED data.
- Every row cites the constraint table line it was checked against.
- Note the default state at boot and whether it matters (an LED data line
  floating at boot may show garbage on addressable LEDs).
- Status of the pin map: `DRAFT` → `READY_FOR_REVIEW`. Only a human sets
  `APPROVED`.

### 4. Power the ESP32

Document how the board is powered (USB, 5 V pin, 3V3 pin) and the risks of
powering from USB and an external 5 V supply at the same time. Use the
board's schematic to state what is actually present (e.g. a diode on the
USB 5 V line or not). If no schematic exists, state `UNKNOWN` and recommend
one supply path only.

## Outputs

- `knowledge/esp32-board.md` — exact board identity with evidence.
- `knowledge/esp32-gpio-constraints.md` — cited constraint table.
- `design/pin-map.md` — pin assignments with status header
  (`DRAFT` / `READY_FOR_REVIEW`).
- ESP32 power-path section in `design/electrical-design.md` (shared with
  the electrical-design skill).

## Validation

- [ ] Exact board/module recorded with evidence (photo/listing), or the
      pin map is blocked.
- [ ] Every pin in the pin map is checked against every constraint category.
- [ ] Constraint table values cite datasheet pages.
- [ ] No pin connects a voltage above the datasheet limit to a GPIO.
- [ ] Physical header labels in diagrams match the identified board.
- [ ] Firmware `#define`s / config match `design/pin-map.md` exactly.
