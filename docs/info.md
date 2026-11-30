## How it works

This design implements two traffic-light sequences on a single chip (`tt_um_SEMAFORO`), selected by `ui[0]` (`ui_in[0]`) and driven sequentially using `clk` and active-low reset `rst_n`.

* **Traffic Light 1 (`ui[0] = 0`):** Cycles through **Green -> Yellow -> Red** (`uo[0]` = Green 1, `uo[1]` = Yellow 1, `uo[2]` = Red 1), advancing every `STEP_CYCLES` clock cycles.
* **Traffic Light 2 (`ui[0] = 1`):** Switches to the second traffic light with the sequence **Red -> Yellow -> Green** (`uo[3]` = Green 2, `uo[4]` = Yellow 2, `uo[5]` = Red 2), advancing every `STEP_CYCLES` clock cycles.
* **Unused pins:** `uo[7:6]`, `uio[7:0]` outputs, and `uio[7:0]` output-enable signals are driven to `0`.

## How to test

1. Enable the design (`ena = 1`), apply active-low reset (`rst_n = 0`) for several `clk` cycles, and release reset (`rst_n = 1`).
2. With `ui[0] = 0`, clock the design across `STEP_CYCLES` intervals and verify that `uo[2:0]` steps through Green (`001`), Yellow (`010`), and Red (`100`) while `uo[5:3]` stays `000`.
3. Set `ui[0] = 1`, clock across `STEP_CYCLES` intervals, and verify that `uo[5:3]` steps through Red (`100`), Yellow (`010`), and Green (`001`) while `uo[2:0]` stays `000`.

## External hardware

* **1 selector switch or push button** on `ui[0]` to choose between Traffic Light 1 (`0`) and Traffic Light 2 (`1`).
* **6 LEDs** (with current-limiting resistors) on `uo[5:0]` (`uo[2:0]` for the first traffic light and `uo[5:3]` for the second), or a PMOD/LED indicator board.
