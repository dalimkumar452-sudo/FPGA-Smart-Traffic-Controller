import subprocess
import tkinter as tk
import threading
import os
import time  # <-- এটি নতুন যুক্ত করা হয়েছে

# --- GUI Setup ---
root = tk.Tk()
root.title("Advanced VLSI Dashboard: Traffic Light Controller")
root.geometry("400x300")
root.configure(bg="#2c3e50")

# Title Label
title = tk.Label(root, text="Real-Time FPGA Simulation", font=("Helvetica", 14, "bold"), fg="white", bg="#2c3e50")
title.pack(pady=10)

# Frames for NS and EW Lights
frame = tk.Frame(root, bg="#2c3e50")
frame.pack(pady=20)

ns_label = tk.Label(frame, text="North-South", fg="white", bg="#2c3e50", font=("Helvetica", 12))
ns_label.grid(row=0, column=0, padx=20)

ew_label = tk.Label(frame, text="East-West", fg="white", bg="#2c3e50", font=("Helvetica", 12))
ew_label.grid(row=0, column=1, padx=20)

# Canvas for drawing lights (Circles)
canvas = tk.Canvas(frame, width=200, height=80, bg="#34495e", highlightthickness=0)
canvas.grid(row=1, column=0, columnspan=2, pady=10)

# Default Light Colors (Grey means OFF)
ns_light = canvas.create_oval(30, 20, 70, 60, fill="grey")
ew_light = canvas.create_oval(130, 20, 170, 60, fill="grey")

# Function to update colors based on Verilog output
def update_lights(ns_g, ns_y, ns_r, ew_g, ew_y, ew_r):
    # Update NS Light
    if ns_g == '1': canvas.itemconfig(ns_light, fill="#2ecc71") # Green
    elif ns_y == '1': canvas.itemconfig(ns_light, fill="#f1c40f") # Yellow
    elif ns_r == '1': canvas.itemconfig(ns_light, fill="#e74c3c") # Red
    else: canvas.itemconfig(ns_light, fill="grey")
    
    # Update EW Light
    if ew_g == '1': canvas.itemconfig(ew_light, fill="#2ecc71") # Green
    elif ew_y == '1': canvas.itemconfig(ew_light, fill="#f1c40f") # Yellow
    elif ew_r == '1': canvas.itemconfig(ew_light, fill="#e74c3c") # Red
    else: canvas.itemconfig(ew_light, fill="grey")

# --- Background Task to Run Verilog ---
def run_verilog():
    # 컴পাইল (Compile)
    os.system("iverilog -o traffic_sim rtl/traffic_controller.v tb/tb_traffic_controller.v")
    
    # সিমুলেশন রান এবং ডেটা পড়া
    process = subprocess.Popen(['vvp', 'traffic_sim'], stdout=subprocess.PIPE, text=True)
    
    for line in process.stdout:
        if "North-South" in line:
            try:
                parts = line.split('|')
                ns_part = parts[1]
                ew_part = parts[2]
                
                ns_g = ns_part[ns_part.find('G:')+2]
                ns_y = ns_part[ns_part.find('Y:')+2]
                ns_r = ns_part[ns_part.find('R:')+2]
                
                ew_g = ew_part[ew_part.find('G:')+2]
                ew_y = ew_part[ew_part.find('Y:')+2]
                ew_r = ew_part[ew_part.find('R:')+2]
                
                # GUI আপডেট করা
                root.after(0, update_lights, ns_g, ns_y, ns_r, ew_g, ew_y, ew_r)
                
                # আধা সেকেন্ড অপেক্ষা করা যাতে লাইট পরিবর্তন চোখে দেখা যায়
                time.sleep(0.5) 
                
            except Exception as e:
                print(f"Error parsing line: {line}")
                pass

# Thread Start
thread = threading.Thread(target=run_verilog, daemon=True)
thread.start()

root.mainloop()