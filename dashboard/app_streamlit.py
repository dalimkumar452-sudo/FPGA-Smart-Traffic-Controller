import streamlit as st
import streamlit.components.v1 as components
import random
import pandas as pd
import time

# --- 1. Page Configuration ---
st.set_page_config(page_title="Smart City Traffic Control", layout="wide", initial_sidebar_state="expanded")

# --- 2. Custom CSS ---
st.markdown("""
    <style>
    .metric-card {
        background-color: #1e2730;
        padding: 15px;
        border-radius: 10px;
        text-align: center;
        border: 1px solid #2b3a4a;
    }
    .metric-value { font-size: 24px; font-weight: bold; color: #00d2ff; }
    .metric-timer { font-size: 24px; font-weight: bold; color: #f1c40f; } /* Yellow for timer */
    .metric-label { font-size: 14px; color: #a1b1c1; }
    </style>
""", unsafe_allow_html=True)

# --- 3. FSM States with Real-Time Durations (in seconds) ---
states = [
    {"name": "S0 (NS Green, EW Red)", "ns": ('1','0','0'), "ew": ('0','0','1'), "duration": 30},
    {"name": "S1 (NS Yellow, EW Red)", "ns": ('0','1','0'), "ew": ('0','0','1'), "duration": 5},
    {"name": "S2 (NS Red, EW Green)", "ns": ('0','0','1'), "ew": ('1','0','0'), "duration": 30},
    {"name": "S3 (NS Red, EW Yellow)", "ns": ('0','0','1'), "ew": ('0','1','0'), "duration": 5}
]

# --- 4. Session State Management ---
if 'fsm_state' not in st.session_state: st.session_state.fsm_state = 0
if 'emergency' not in st.session_state: st.session_state.emergency = False
if 'auto_mode' not in st.session_state: st.session_state.auto_mode = False
if 'timer' not in st.session_state: st.session_state.timer = states[0]['duration']
if 'chart_data' not in st.session_state: 
    st.session_state.chart_data = pd.DataFrame(columns=['NS_Traffic', 'EW_Traffic'])

# --- 5. Sidebar Controls ---
with st.sidebar:
    st.markdown("## ⚙️ Admin Control Panel")
    st.markdown("Manage intersection logic manually or set it to Auto.")
    st.markdown("---")
    
    # Auto Mode Toggle
    auto_toggle = st.toggle("🤖 Auto Mode (Timer)", value=st.session_state.auto_mode)
    st.session_state.auto_mode = auto_toggle
    
    st.markdown("---")
    
    if st.button("⏭️ Next FSM State (Manual)", use_container_width=True):
        st.session_state.emergency = False
        st.session_state.fsm_state = (st.session_state.fsm_state + 1) % 4
        # Reset timer for the new state
        st.session_state.timer = states[st.session_state.fsm_state]['duration']
        
    if st.button("🚨 Emergency Override", use_container_width=True):
        st.session_state.emergency = True
        st.session_state.auto_mode = False # Turn off auto mode in emergency

    if st.button("🔄 System Reset", use_container_width=True):
        st.session_state.emergency = False
        st.session_state.auto_mode = False
        st.session_state.fsm_state = 0
        st.session_state.timer = states[0]['duration']
        st.session_state.chart_data = pd.DataFrame(columns=['NS_Traffic', 'EW_Traffic'])
        
    st.markdown("---")
    st.caption("System Status: " + ("AUTO RUNNING" if st.session_state.auto_mode else "MANUAL"))

# --- 6. Main Dashboard Area ---
st.title("🌐 Smart Intersection Overview")
st.markdown("Real-time monitoring of FPGA-based traffic finite state machine (FSM).")

# Metrics
m1, m2, m3, m4 = st.columns(4)
current_state_name = "EMERGENCY (ALL RED)" if st.session_state.emergency else states[st.session_state.fsm_state]['name']

with m1: st.markdown(f"<div class='metric-card'><div class='metric-label'>Current FSM State</div><div class='metric-value'>{current_state_name[:2]}</div></div>", unsafe_allow_html=True)
with m2: 
    # Timer Display
    timer_display = "⏸️ Paused" if st.session_state.emergency else f"⏱️ {st.session_state.timer} sec"
    st.markdown(f"<div class='metric-card'><div class='metric-label'>Time Remaining</div><div class='metric-timer'>{timer_display}</div></div>", unsafe_allow_html=True)
with m3: st.markdown(f"<div class='metric-card'><div class='metric-label'>Vehicles Waiting</div><div class='metric-value'>{random.randint(10, 50)}</div></div>", unsafe_allow_html=True)
with m4: st.markdown("<div class='metric-card'><div class='metric-label'>System Power</div><div class='metric-value'>1.2V Normal</div></div>", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# --- 7. Live Map & Charts ---
col_map, col_chart = st.columns([1.2, 2])

def get_light_color(g, y, r):
    if g == '1': return "#2ecc71" # Green
    if y == '1': return "#f1c40f" # Yellow
    if r == '1': return "#e74c3c" # Red
    return "#34495e" # Grey/Off

def generate_intersection_map(ns_color, ew_color):
    return f"""
    <div style="position: relative; width: 300px; height: 300px; background-color: #1e2730; margin: 0 auto; border-radius: 15px; border: 2px solid #2b3a4a; overflow: hidden; box-shadow: 0 4px 10px rgba(0,0,0,0.5);">
        <div style="position: absolute; width: 100%; height: 100%; background-color: #27372d;"></div>
        <div style="position: absolute; top: 0; left: 100px; width: 100px; height: 300px; background-color: #3b4248;"></div>
        <div style="position: absolute; top: 100px; left: 0; width: 300px; height: 100px; background-color: #3b4248;"></div>
        <div style="position: absolute; top: 0; left: 148px; width: 4px; height: 100px; background-color: transparent; border-left: 3px dashed #f1c40f;"></div>
        <div style="position: absolute; top: 200px; left: 148px; width: 4px; height: 100px; background-color: transparent; border-left: 3px dashed #f1c40f;"></div>
        <div style="position: absolute; top: 148px; left: 0; width: 100px; height: 4px; background-color: transparent; border-top: 3px dashed #f1c40f;"></div>
        <div style="position: absolute; top: 148px; left: 200px; width: 100px; height: 4px; background-color: transparent; border-top: 3px dashed #f1c40f;"></div>
        <div style="position: absolute; top: 90px; left: 100px; width: 100px; height: 10px; background-image: repeating-linear-gradient(90deg, #fff, #fff 10px, transparent 10px, transparent 20px);"></div>
        <div style="position: absolute; top: 200px; left: 100px; width: 100px; height: 10px; background-image: repeating-linear-gradient(90deg, #fff, #fff 10px, transparent 10px, transparent 20px);"></div>
        <div style="position: absolute; top: 100px; left: 90px; width: 10px; height: 100px; background-image: repeating-linear-gradient(0deg, #fff, #fff 10px, transparent 10px, transparent 20px);"></div>
        <div style="position: absolute; top: 100px; left: 200px; width: 10px; height: 100px; background-image: repeating-linear-gradient(0deg, #fff, #fff 10px, transparent 10px, transparent 20px);"></div>
        <div style="position: absolute; top: 70px; left: 165px; width: 16px; height: 16px; border-radius: 50%; background-color: {ns_color}; box-shadow: 0 0 12px {ns_color}; border: 1px solid #111;"></div>
        <div style="position: absolute; top: 215px; left: 120px; width: 16px; height: 16px; border-radius: 50%; background-color: {ns_color}; box-shadow: 0 0 12px {ns_color}; border: 1px solid #111;"></div>
        <div style="position: absolute; top: 120px; left: 215px; width: 16px; height: 16px; border-radius: 50%; background-color: {ew_color}; box-shadow: 0 0 12px {ew_color}; border: 1px solid #111;"></div>
        <div style="position: absolute; top: 165px; left: 70px; width: 16px; height: 16px; border-radius: 50%; background-color: {ew_color}; box-shadow: 0 0 12px {ew_color}; border: 1px solid #111;"></div>
        <div style="position: absolute; top: 10px; left: 135px; color: white; font-size: 12px; font-weight: bold;">North</div>
        <div style="position: absolute; bottom: 10px; left: 135px; color: white; font-size: 12px; font-weight: bold;">South</div>
        <div style="position: absolute; top: 140px; left: 10px; color: white; font-size: 12px; font-weight: bold;">West</div>
        <div style="position: absolute; top: 140px; right: 10px; color: white; font-size: 12px; font-weight: bold;">East</div>
    </div>
    """

with col_map:
    st.markdown("<h3 style='text-align: center;'>🗺️ Live Intersection Map</h3>", unsafe_allow_html=True)
    if st.session_state.emergency:
        ns_col = get_light_color('0', '0', '1')
        ew_col = get_light_color('0', '0', '1')
    else:
        current_state = states[st.session_state.fsm_state]
        ns_col = get_light_color(*current_state['ns'])
        ew_col = get_light_color(*current_state['ew'])
        
    components.html(generate_intersection_map(ns_col, ew_col), height=320)

with col_chart:
    st.markdown("### 📊 Traffic Density Simulation")
    new_data = pd.DataFrame({'NS_Traffic': [random.randint(20, 100)], 'EW_Traffic': [random.randint(20, 100)]})
    st.session_state.chart_data = pd.concat([st.session_state.chart_data, new_data], ignore_index=True)
    if len(st.session_state.chart_data) > 20:
        st.session_state.chart_data = st.session_state.chart_data.tail(20)
    st.line_chart(st.session_state.chart_data, height=250, use_container_width=True)

st.markdown("---")
st.markdown("### 📝 System Log")
st.code(f"> FSM Running on State: {current_state_name}\n> Auto Mode: {'ON' if st.session_state.auto_mode else 'OFF'}\n> Output NS: {states[st.session_state.fsm_state]['ns']} | Output EW: {states[st.session_state.fsm_state]['ew']}", language="bash")

# --- 8. Auto-Run Timer Logic (Heartbeat of the system) ---
if st.session_state.auto_mode and not st.session_state.emergency:
    # 1 সেকেন্ড অপেক্ষা করবে
    time.sleep(1)
    # টাইমার থেকে 1 কমাবে
    st.session_state.timer -= 1
    
    # টাইমার 0 হয়ে গেলে পরের স্টেটে যাবে
    if st.session_state.timer <= 0:
        st.session_state.fsm_state = (st.session_state.fsm_state + 1) % 4
        # নতুন স্টেটের সময় সেট করবে (যেমন 30s বা 5s)
        st.session_state.timer = states[st.session_state.fsm_state]['duration']
        
    # পেজটিকে রিলোড করবে লাইভ দেখানোর জন্য
    st.rerun()