# SPDX-FileCopyrightText: © 2024 Tiny Tapeout
# SPDX-License-Identifier: Apache-2.0

import cocotb
from cocotb.clock import Clock
from cocotb.triggers import ClockCycles


def luces_semaforo(uo_val: int):
    verde = (uo_val >> 0) & 1
    amarillo = (uo_val >> 1) & 1
    rojo = (uo_val >> 2) & 1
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
    rojo, amarillo, verde = luces_semaforo(int(dut.uo_out.value))
    dut._log.info(f"X=0 -> ROJO={rojo}, AMARILLO={amarillo}, VERDE={verde}")
    # TODO: Ajusta esta aserción según lo que deba encender cuando X=0
    # assert (rojo, amarillo, verde) == (1, 0, 0)

    # Probar con X (ui_in[0]) = 1
    dut.ui_in.value = 1
    await ClockCycles(dut.clk, 1)
    rojo, amarillo, verde = luces_semaforo(int(dut.uo_out.value))
    dut._log.info(f"X=1 -> ROJO={rojo}, AMARILLO={amarillo}, VERDE={verde}")
    # TODO: Ajusta esta aserción según lo que deba encender cuando X=1
    # assert (rojo, amarillo, verde) == (0, 0, 1)
