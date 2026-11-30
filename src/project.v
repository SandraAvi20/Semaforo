/*
 * Copyright (c) 2024 Sandra Avila Baez 
 * SPDX-License-Identifier: Apache-2.0
 */

`default_nettype none

module tt_um_SEMAFORO (
    input  wire [7:0] ui_in,    // Dedicated inputs
    output wire [7:0] uo_out,   // Dedicated outputs
    input  wire [7:0] uio_in,   // IOs: Input path
    output wire [7:0] uio_out,  // IOs: Output path
    output wire [7:0] uio_oe,   // IOs: Enable path (active high: 0=input, 1=output)
    input  wire       ena,      // always 1 when the design is powered, so you can ignore it
    input  wire       clk,      // clock
    input  wire       rst_n     // reset_n - low to reset
);

  // Entrada de control X
  wire X = ui_in[0];

  // Salidas del semáforo
  reg verde;
  reg amarillo;
  reg rojo;

  // TODO: Define aquí cómo cambian verde, amarillo y rojo según X, clk y rst_n
  always @(*) begin
    verde    = 1'b0;
    amarillo = 1'b0;
    rojo     = 1'b0;
  end

  assign uo_out[0]   = verde;     // VERDE
  assign uo_out[1]   = amarillo;  // AMARILLO
  assign uo_out[2]   = rojo;      // ROJO
  assign uo_out[7:3] = 5'b0;

  assign uio_out = 8'b0;
  assign uio_oe  = 8'b0;

  wire _unused = &{ui_in[7:1], uio_in, ena, clk, rst_n, 1'b0};

endmodule
