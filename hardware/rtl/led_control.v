// Reconstructed from slide 45 of the academic presentation.
module led_control (
    input wire [3:0] btns_4bits,
    output reg [3:0] leds_4bits
);
    always @* begin
        leds_4bits = 4'b0000;
        if (btns_4bits[0]) leds_4bits[0] = 1'b1;
        if (btns_4bits[1]) leds_4bits[1] = 1'b1;
        if (btns_4bits[2]) leds_4bits[2] = 1'b1;
        if (btns_4bits[3]) leds_4bits[3] = 1'b1;
    end
endmodule
