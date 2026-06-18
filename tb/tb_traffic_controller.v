`timescale 1ns / 1ps

module tb_traffic_controller;

    // Inputs
    reg clk;
    reg rst;

    // Outputs
    wire ns_g, ns_y, ns_r;
    wire ew_g, ew_y, ew_r;

    // DUT
    traffic_controller uut (
        .clk(clk), 
        .rst(rst), 
        .ns_g(ns_g), .ns_y(ns_y), .ns_r(ns_r), 
        .ew_g(ew_g), .ew_y(ew_y), .ew_r(ew_r)
    );

    // Clock Generation
    always #5 clk = ~clk;

    initial begin
        // পাইথন যেন সহজে পড়তে পারে তার জন্য $monitor
        $monitor("Time: %0t | North-South: [G:%b Y:%b R:%b] | East-West: [G:%b Y:%b R:%b]", 
                 $time, ns_g, ns_y, ns_r, ew_g, ew_y, ew_r);

        clk = 0;
        rst = 1;
        
        #20 rst = 0;

        // সিমুলেশনটি দীর্ঘ সময় চলার জন্য অনেক বড় ভ্যালু দেওয়া হলো
        #2000;
        
        $display("Simulation Complete!");
        $finish;
    end
endmodule