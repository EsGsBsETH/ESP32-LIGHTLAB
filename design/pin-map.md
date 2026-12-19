# Pin map

Status: READY_FOR_REVIEW. Revision 2 (GPIO16 → GPIO26 per review R2), 2026-12-19. Not verified on hardware.

Boards: ESP32 DevKit V1 (30-pin). Board A ESP-WROOM-32, board B generic
ESP-32 module (variant UNVERIFIED). Both boards print "D26" for GPIO26.
Either board can go in either light.

| Light | GPIO | Board silk | Function | Goes to | Level |
|---|---|---|---|---|---|
| Dining | GPIO26 | D26 | PWM (WLED "PWM White", 1 ch) | 74AHCT125 pin 2 (1A) | 3.3 V |
| Mirror | GPIO26 | D26 | WS281x data (WLED, GRB, 126 LEDs) | 74AHCT125 pin 2 (1A) | 3.3 V |
| Both | — | VIN | 5.0 V in from LM2596 OUT+ | — | 5 V |
| Both | — | GND | common ground | LM2596 OUT− | — |

74AHCT125 (PDIP-14, TI datasheet Table 4-1): 1OE=1, 1A=2, 1Y=3, 2OE=4, 2A=5,
2Y=6, GND=7, 3Y=8, 3A=9, 3OE=10, 4Y=11, 4A=12, 4OE=13, VCC=14.
