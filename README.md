# Raspberry Pi Pico W LED Controller

A single red LED controller written in MicroPython. Enter `1` in the Wokwi serial terminal to turn the LED on, or `0` to turn it off.

## Hardware and wiring

- Board shown in the saved Wokwi project: Raspberry Pi Pico 2 W
- LED signal: GP17
- The LED returns to GND through a current-limiting resistor
- The requested resistor value is 220Ω. The source Wokwi project currently specifies 1,000Ω in `diagram.json`; that file is preserved as retrieved. Update the Wokwi resistor before describing the simulation as using 220Ω.

## Files

- `main.py` — MicroPython serial-command loop
- `diagram.json` — circuit retrieved from the Wokwi project
- `screenshots/simulation.png` — successful ON/OFF simulation screenshot

## Wokwi simulation

[Open the LED controller simulation](https://wokwi.com/projects/481457132286806017)
