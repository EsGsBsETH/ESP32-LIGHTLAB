# Wiring diagrams

Status: READY_FOR_REVIEW. Generated from `connections.md`. **Not verified on
hardware.** Thick lines = power, dashed = signal.

## Dining

```mermaid
flowchart LR
  PSU["XLG-150-24-A<br/>24 V CV"] ==>|+24V| F1["Fuse F1<br/>6.3 A T"]
  F1 ==> MOSIN["XY-MOS VIN+"]
  F1 ==>|F3 1 A| BUCK["LM2596<br/>IN 24 V → OUT 5.0 V"]
  BUCK ==>|5 V| ESP["ESP32 DevKit V1<br/>VIN"]
  BUCK ==>|5 V| LS["74AHCT125<br/>VCC pin14"]
  ESP -.->|GPIO26 3.3 V| LS
  LS -.->|1Y 5 V PWM| TRIG["XY-MOS TRIG/PWM"]
  MOSIN ==> OUTP["XY-MOS OUT+"] ==>|+24V| STRIP["24 V warm-white strip 4.72 m"]
  STRIP ==>|−| OUTN["XY-MOS OUT− (switched)"]
  PSU ---|GND common| GND((GND))
  BUCK --- GND
  ESP --- GND
  LS --- GND
  TRIG --- GND
```

## Mirror

```mermaid
flowchart LR
  DRV["LETARON AED15-12V<br/>12 V CV 15 W"] ==>|+12V| F2["Fuse F2<br/>1.6 A T"]
  F2 ==> STRIP["WS2815 strip 2.1 m / 126 LEDs<br/>+12V, GND, DI, BI"]
  F2 ==>|F4 1 A| BUCK["LM2596<br/>IN 12 V → OUT 5.0 V"]
  CAP["470 µF 25 V<br/>at strip start"] --- STRIP
  BUCK ==>|5 V| ESP["ESP32 DevKit V1<br/>VIN"]
  BUCK ==>|5 V| LS["74AHCT125<br/>VCC pin14"]
  ESP -.->|GPIO26 3.3 V| LS
  LS -.->|1Y 5 V data| STRIP
  DRV ---|GND common| GND((GND))
  STRIP ---|GND + BI| GND
  BUCK --- GND
  ESP --- GND
  LS --- GND
```
