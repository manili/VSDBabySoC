module dac_6bit_tb;

   reg [5:0] D;
   real VREFH;
   real VREFL;
   real OUT;

   avsddac uut (
      .OUT(OUT),
      .D(D),
      .VREFH(VREFH),
      .VREFL(VREFL)
   );

   initial begin
      VREFH = 3.3;
      VREFL = 0.0;

      D = 0;
      #10;
      $display("D = %0d, OUT = %0.12f V", D, OUT);

      D = 1;
      #10;
      $display("D = %0d, OUT = %0.12f V", D, OUT);

      D = 32;
      #10;
      $display("D = %0d, OUT = %0.12f V", D, OUT);

      D = 63;
      #10;
      $display("D = %0d, OUT = %0.12f V", D, OUT);

      $finish;
   end

endmodule
