`timescale 1ns / 1ps

module traffic_controller (
    input clk,          // System clock
    input rst,          // Active high reset
    output reg ns_g, ns_y, ns_r, // North-South lights
    output reg ew_g, ew_y, ew_r  // East-West lights
);

    // State Encoding
    parameter S0 = 2'b00; // NS Green, EW Red
    parameter S1 = 2'b01; // NS Yellow, EW Red
    parameter S2 = 2'b10; // NS Red, EW Green
    parameter S3 = 2'b11; // NS Red, EW Yellow
    
    reg [1:0] current_state, next_state;
    reg [3:0] counter; // Timer counter
    
    // State Memory & Timer
    always @(posedge clk or posedge rst) begin
        if (rst) begin
            current_state <= S0;
            counter <= 0;
        end else begin
            if ((current_state == S0 || current_state == S2) && counter < 10) begin
                counter <= counter + 1;
            end else if ((current_state == S1 || current_state == S3) && counter < 3) begin
                counter <= counter + 1;
            end else begin
                current_state <= next_state;
                counter <= 0;
            end
        end
    end

    // Next State Logic
    always @(*) begin
        case (current_state)
            S0: next_state = S1;
            S1: next_state = S2;
            S2: next_state = S3;
            S3: next_state = S0;
            default: next_state = S0;
        endcase
    end

    // Output Logic (Moore Machine)
    always @(*) begin
        // Default all off
        ns_g = 0; ns_y = 0; ns_r = 0;
        ew_g = 0; ew_y = 0; ew_r = 0;
        
        case (current_state)
            S0: begin ns_g = 1; ew_r = 1; end
            S1: begin ns_y = 1; ew_r = 1; end
            S2: begin ns_r = 1; ew_g = 1; end
            S3: begin ns_r = 1; ew_y = 1; end
        endcase
    end
endmodule