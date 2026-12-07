`timescale 1ns/1ps
// New exhaustive testbench for the reconstructed LED logic.
module led_control_tb;
    reg [3:0] buttons;
    wire [3:0] leds;
    integer i;
    led_control dut (.btns_4bits(buttons), .leds_4bits(leds));
    initial begin
        for (i=0; i<16; i=i+1) begin
            buttons = i[3:0];
            #10;
            if (leds !== buttons) $fatal(1, "Mismatch for %b", buttons);
        end
        $display("PASS: all 16 button patterns");
        $finish;
    end
endmodule
