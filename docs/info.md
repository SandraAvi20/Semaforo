## How it works

Semaforo G is a three-light traffic control design (**Green**, **Yellow**, and **Red**). It takes control input `X` (`ui[0]`) and drives the three light outputs `VERDE` (`uo[0]`), `AMARILLO` (`uo[1]`), and `ROJO` (`uo[2]`) according to the state or transition logic defined in the design.

## How to test

1. Apply stimulus to input `ui[0]` (`X`) and observe the output states on `uo[0]` (`VERDE`), `uo[1]` (`AMARILLO`), and `uo[2]` (`ROJO`).
2. Verify that the transitions between green, yellow, and red match the expected behavior for `X`.

## External hardware

Three LEDs (green, yellow, and red) or a PMOD/LED indicator connected to outputs `uo[0]`–`uo[2]`, if testing on hardware.
