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

  // 0 = Semaforo 1 (Verde -> Amarillo -> Rojo)
  // 1 = Semaforo 2 (Rojo -> Amarillo -> Verde)
  wire sel = ui_in[0];

  // Ciclos de reloj por cada paso de la secuencia
  parameter integer STEP_CYCLES = 10;

  reg [31:0] cnt;
  reg [1:0]  paso;     // 0, 1, 2
  reg        sel_prev;

  reg v1, a1, r1;
  reg v2, a2, r2;

  always @(posedge clk or negedge rst_n) begin
    if (!rst_n) begin
      cnt      <= 32'd0;
      paso     <= 2'd0;
      sel_prev <= 1'b0;
    end else if (ena) begin
      sel_prev <= sel;
      if (sel != sel_prev) begin
        cnt  <= 32'd0;
        paso <= 2'd0;
      end else if (cnt == STEP_CYCLES - 1) begin
        cnt <= 32'd0;
        if (paso == 2'd2)
          paso <= 2'd0;
        else
          paso <= paso + 2'd1;
      end else begin
        cnt <= cnt + 32'd1;
      end
    end
  end

  always @(*) begin
    v1 = 1'b0; a1 = 1'b0; r1 = 1'b0;
    v2 = 1'b0; a2 = 1'b0; r2 = 1'b0;

    if (sel == 1'b0) begin
      // Semaforo 1: Verde -> Amarillo -> Rojo
      case (paso)
        2'd0:    v1 = 1'b1; // Verde
        2'd1:    a1 = 1'b1; // Amarillo
        2'd2:    r1 = 1'b1; // Rojo
        default: v1 = 1'b1;
      endcase
    end else begin
      // Semaforo 2: Rojo -> Amarillo -> Verde
      case (paso)
        2'd0:    r2 = 1'b1; // Rojo
        2'd1:    a2 = 1'b1; // Amarillo
        2'd2:    v2 = 1'b1; // Verde
        default: r2 = 1'b1;
      endcase
    end
  end

  assign uo_out[0]   = v1;     // VERDE 1
  assign uo_out[1]   = a1;     // AMARILLO 1
  assign uo_out[2]   = r1;     // ROJO 1
  assign uo_out[3]   = v2;     // VERDE 2
  assign uo_out[4]   = a2;     // AMARILLO 2
  assign uo_out[5]   = r2;     // ROJO 2
  assign uo_out[7:6] = 2'b00;

  assign uio_out = 8'b00000000;
  assign uio_oe  = 8'b00000000;

  wire _unused = &{ui_in[7:1], uio_in, 1'b0};

endmodule
