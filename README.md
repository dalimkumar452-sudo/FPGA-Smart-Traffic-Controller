# 🚦 FPGA-Based Smart Traffic Light Controller & Digital Twin Simulation

![Project Status](https://img.shields.io/badge/Status-Completed-success)
![Hardware](https://img.shields.io/badge/Hardware-Verilog%20HDL-orange)
![Software](https://img.shields.io/badge/Software-Python%20%7C%20Streamlit-blue)

## 📖 Overview
This project presents a complete system-level design of a **4-way Smart Traffic Light Controller**. It bridges the gap between Core Hardware Engineering and System Emulation by utilizing a hardware-software co-design approach. 

The project consists of two major components:
1. **Core Hardware Design (RTL):** A robust Finite State Machine (FSM) developed in Verilog HDL.
2. **Digital Twin Simulation:** A real-time, interactive web dashboard built with Python and Streamlit to emulate the hardware behavior, making it accessible for non-technical stakeholders and system verification without requiring a physical FPGA board.

## ✨ Key Features
* **Verilog FSM Architecture:** 4 distinct states ensuring safe traffic flow across North-South and East-West intersections.
* **Real-Time Digital Twin:** A cloud-ready Streamlit dashboard that mimics the hardware FSM logic in software.
* **Live Intersection Map:** Interactive 2D visualization of the intersection responding to state changes.
* **Dual Operation Modes:** * `Auto Mode:` Hardware timer emulation (30s Green, 5s Yellow).
  * `Manual Mode:` Step-by-step state transition for debugging.
* **Emergency Interrupt:** Immediate system override button forcing all signals to RED for emergency vehicles.
* **Traffic Density Analytics:** Simulated live line charts tracking vehicle wait times and intersection load.

## 📂 Project Structure
```text
FPGA-Smart-Traffic-Controller/
│
├── rtl/
│   └── traffic_controller.v       # Core Verilog HDL logic for the FSM
│
├── tb/
│   └── tb_traffic_controller.v    # Testbench for Icarus Verilog/ModelSim verification
│
├── dashboard/
│   └── app_streamlit.py           # Digital Twin emulation script (Python/Streamlit)
│
└── README.md                      # Project documentation
🛠️ Technologies UsedHardware Level: Verilog HDL, Icarus Verilog (for RTL verification), GTKWave.System Emulation Level: Python 3.x, Streamlit, Pandas (Data processing), HTML/CSS (Custom UI widgets).🚀 How to Run the Digital Twin SimulationClone the repository:Bashgit clone https://github.com/dalimkumar452-sudo/FPGA-Smart-Traffic-Controller.git
cd FPGA-Smart-Traffic-Controller
Install the required Python libraries:Bashpip install streamlit pandas
Run the Dashboard:Bashpython -m streamlit run dashboard/app_streamlit.py
The dashboard will automatically open in your default web browser at http://localhost:8501.💡 System Architecture (FSM States)StateNorth-South SignalEast-West SignalDuration (Auto Mode)S0🟢 Green🔴 Red30 SecondsS1🟡 Yellow🔴 Red5 SecondsS2🔴 Red🟢 Green30 SecondsS3🔴 Red🟡 Yellow5 Seconds

👨‍💻 Author  DALIM KUMAR 
 VLSI & Hardware System Design Enthusiast 
 linkdin : www.linkedin.com/in/dalim-kumar-612038402 
  email :dalimkumar452@gmail.com 
 If you find this project interesting, feel free to give it a ⭐