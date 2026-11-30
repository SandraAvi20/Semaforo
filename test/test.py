# SPDX-FileCopyrightText: © 2024 Tiny Tapeout
# SPDX-License-Identifier: Apache-2.0

import cocotb
from cocotb.clock import Clock
from cocotb.triggers import ClockCycles


def leer_luces(uo_logic):
    # uo_out[0] = VERDE, uo_out[1] = AMARILLO, uo_out[2] = ROJO
    verde = str(uo_logic[0]).lower()
    amarillo = str(uo_logic[1]).lower()
    rojo = str(uo_logic[2]).lower()
    return rojo, amarillo, verde


@cocotb.test()
async def test_project(dut):
    dut._log.info("Start")

    # Set the clock period to 10 us (100 KHz)
    clock = Clock(dut.clk, 10, unit="us")
    cocotb.start_soon(clock.start())

    # Reset
    dut._log.info("Reset")
    dut.ena.value = 1
    dut.ui_in.value = 0
    dut.uio_in.value = 0
    dut.rst_n.value = 0
    await ClockCycles(dut.clk, 10)
    dut.rst_n.value = 1

    dut._log.info("Test project behavior")

    # Probar con X (ui_in[0]) = 0
    dut.ui_in.value = 0
    await ClockCycles(dut.clk, 1)
    dut._log.info(f"uo_out raw (X=0): {dut.uo_out.value.binstr}")
    rojo, amarillo, verde = leer_luces(dut.uo_out.value)
    dut._log.info(f"X=0 -> ROJO={rojo}, AMARILLO={amarillo}, VERDE={verde}")

    # Probar con X (ui_in[0]) = 1
    dut.ui_in.value = 1
    await ClockCycles(dut.clk, 1)
    dut._log.info(f"uo_out raw (X=1): {dut.uo_out.value.binstr}")
    rojo, amarillo, verde = leer_luces(dut.uo_out.value)
    dut._log.info(f"X=1 -> ROJO={rojo}, AMARILLO={amarillo}, VERDE={verde}")
