`timescale 1ns / 1ps

module clock_divider (
    input clk_in,      // High frequency input clock (e.g., 50MHz)
    input rst,         // Asynchronous reset
    output reg clk_out // 1Hz output clock
);

    // Assuming a 50MHz input clock. 
    // To get 1Hz, we toggle the output every 25,000,000 cycles.
    reg [24:0] count; 

    always @(posedge clk_in or posedge rst) begin
        if (rst) begin
            count <= 0;
            clk_out <= 0;
        end else if (count == 25000000 - 1) begin
            count <= 0;
            clk_out <= ~clk_out; // Toggle the clock
        end else begin
            count <= count + 1;
        end
    end

endmodule