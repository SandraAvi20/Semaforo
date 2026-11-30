# SPDX-FileCopyrightText: © 2024 Tiny Tapeout
# SPDX-License-Identifier: Apache-2.0

import cocotb
from cocotb.clock import Clock
from cocotb.triggers import ClockCycles, RisingEdge, Timer

STEP_CYCLES = 10


def leer_semaforo_1(uo_logic):
    # uo_out[0] = VERDE 1, uo_out[1] = AMARILLO 1, uo_out[2] = ROJO 1
    verde = int(uo_logic[0])
    amarillo = int(uo_logic[1])
    rojo = int(uo_logic[2])
    return rojo, amarillo, verde


def leer_semaforo_2(uo_logic):
    # uo_out[3] = VERDE 2, uo_out[4] = AMARILLO 2, uo_out[5] = ROJO 2
    verde = int(uo_logic[3])
    amarillo = int(uo_logic[4])
    rojo = int(uo_logic[5])
    return rojo, amarillo, verde


async def esperar_flanco_asentado(dut):
    await RisingEdge(dut.clk)
    await Timer(1, unit="ns")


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
    await esperar_flanco_asentado(dut)

    dut._log.info("Probando Semaforo 1 (ui_in[0] = 0): Verde -> Amarillo -> Rojo")
    dut.ui_in.value = 0
    secuencia_s1_esperada = [
        (0, 0, 1),  # Paso 0: Verde
        (0, 1, 0),  # Paso 1: Amarillo
        (1, 0, 0),  # Paso 2: Rojo
    ]

    for idx, esperada in enumerate(secuencia_s1_esperada):
        if idx > 0:
            await ClockCycles(dut.clk, STEP_CYCLES)
            await Timer(1, unit="ns")
        uo_val = dut.uo_out.value
        s1 = leer_semaforo_1(uo_val)
        s2 = leer_semaforo_2(uo_val)
        dut._log.info(
            f"Paso {idx} (SEL=0) | uo_out={uo_val.binstr} | S1(R,A,V)={s1} | S2(R,A,V)={s2}"
        )
        assert s1 == esperada, f"Semaforo 1 paso {idx}: esperado {esperada}, obtenido {s1}"
        assert s2 == (0, 0, 0), f"Semaforo 2 deberia estar apagado con SEL=0, obtenido {s2}"

    dut._log.info("Probando Semaforo 2 (ui_in[0] = 1): Rojo -> Amarillo -> Verde")
    dut.ui_in.value = 1
    await esperar_flanco_asentado(dut)

    secuencia_s2_esperada = [
        (1, 0, 0),  # Paso 0: Rojo
        (0, 1, 0),  # Paso 1: Amarillo
        (0, 0, 1),  # Paso 2: Verde
    ]

    for idx, esperada in enumerate(secuencia_s2_esperada):
        if idx > 0:
            await ClockCycles(dut.clk, STEP_CYCLES)
            await Timer(1, unit="ns")
        uo_val = dut.uo_out.value
        s1 = leer_semaforo_1(uo_val)
        s2 = leer_semaforo_2(uo_val)
        dut._log.info(
            f"Paso {idx} (SEL=1) | uo_out={uo_val.binstr} | S1(R,A,V)={s1} | S2(R,A,V)={s2}"
        )
        assert s2 == esperada, f"Semaforo 2 paso {idx}: esperado {esperada}, obtenido {s2}"
        assert s1 == (0, 0, 0), f"Semaforo 1 deberia estar apagado con SEL=1, obtenido {s1}"
