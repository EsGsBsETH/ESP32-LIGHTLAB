<!-- Saved verbatim from the safety-reviewer agent (read-only). Claude does not edit the status. -->
# Review: dining + mirror electrical design rev 1
Reviewer: safety-reviewer (AI) · Date: 2026-12-19
Status: CHANGES_REQUESTED

Findings (summary of the verbatim record in the project thread):
R1 BLOCKER requirements.md items still OPEN that the design depends on.
R2 BLOCKER board B module variant unverified; GPIO16 not free on PSRAM modules.
R3 BLOCKER WS2815B quiescent 2.1 mA not cited with page / datasheet not stored.
R4 BLOCKER unsourced: ESP32 VOH min, XY-MOS rating, AOD4184A ID, LM2596 max VIN.
R5 BLOCKER XLG-150-24-A ratings to re-confirm against the PDF.
R6 BLOCKER 0.25 mm² buck branch behind a 6.3 A fuse; ampacities unsourced.
R7 MAJOR AS-1 arithmetic: 1.41 W → 118 mA at 12 V, 617 mA left.
R8 MAJOR GPIO floats at boot → add 10 kΩ pull-down on 74AHCT125 input.
R9 MAJOR XY-MOS board circuit unknown → continuity check before build.
R10 MAJOR 13.5 V stop threshold has no margin.
R11 MINOR ABL may underestimate single-colour current → measure R, G, B.
R12 MINOR inconsistent dining margins.
R13 MINOR PWM frequency / switching loss not stated.
R14 MINOR single-end feed of 4.72 m strip.
R15 MINOR data ground return via buck → run GND alongside DI.
R16 NOTE LM2596 must be 5.0 ± 0.1 V (WS2815B VI max 5.3 V).
R17 NOTE quantities of 74AHCT125 and 0.1 µF unknown.
R18 NOTE capacitor ratings adequate.

Human sign-off
Approved by: ______  Date: ______  (filled in by a human only)
Bench checks performed by a human: ______
Nothing in this record was tested on hardware. All figures are calculated.
