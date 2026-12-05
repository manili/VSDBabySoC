
`timescale 1ns / 1ps

module dac_8bit_tb;

    reg [7:0] D;
    real VREFH;
    real VREFL;
    wire real OUT;

    avsddac dut (
        .OUT(OUT),
        .D(D),
        .VREFH(VREFH),
        .VREFL(VREFL)
    );

    initial begin
        VREFL = 0.0;
        VREFH = 3.3;

        D = 0;
        #10;
        $display("D = %0d, OUT = %0.12f V", D, OUT);

        D = 1;
        #10;
        $display("D = %0d, OUT = %0.12f V", D, OUT);

        D = 128;
        #10;
        $display("D = %0d, OUT = %0.12f V", D, OUT);

        D = 255;
        #10;
        $display("D = %0d, OUT = %0.12f V", D, OUT);

        $finish;
    end

endmodule
