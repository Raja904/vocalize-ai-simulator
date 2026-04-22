import streamlit as st
import pandas as pd
import time
import multiprocessing
from main import simulate_conversation
from tts_engine import TTSController

# Page Config
st.set_page_config(
    page_title="NIAT AI Bootcamp - Call Simulator",
    page_icon="📞",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize Session State
if 'results' not in st.session_state:
    st.session_state.results = {}
if 'transcripts' not in st.session_state:
    st.session_state.transcripts = {}
if 'voice_process' not in st.session_state:
    st.session_state.voice_process = None

# Custom CSS
st.markdown("""
<style>
    .stApp { background-color: #0e1117; color: #e0e0e0; }
    .main-header { font-size: 2.5rem; font-weight: 700; color: #00d4ff; margin-bottom: 2rem; }
    .transcript-box { background-color: #161b22; border-left: 4px solid #00d4ff; padding: 1rem; border-radius: 0 8px 8px 0; font-family: 'Courier New', Courier, monospace; font-size: 0.9rem; margin-top: 10px; }
</style>
""", unsafe_allow_html=True)

def play_voice(text):
    if st.session_state.voice_process and st.session_state.voice_process.is_alive():
        st.session_state.voice_process.terminate()
    st.session_state.voice_process = TTSController.start_speaking(text)

def stop_voice():
    if st.session_state.voice_process and st.session_state.voice_process.is_alive():
        st.session_state.voice_process.terminate()
        st.session_state.voice_process = None

st.markdown('<div class="main-header">Vocalize AI: Next-Gen Outbound Simulator</div>', unsafe_allow_html=True)

with st.sidebar:
    st.image("https://via.placeholder.com/150", width=150)
    st.markdown("### Statistics")
    st.metric("Calls Completed", len(st.session_state.results))
    if st.button("🗑️ Reset Demo Data"):
        stop_voice()
        st.session_state.results = {}
        st.session_state.transcripts = {}
        st.rerun()

leads_df = pd.read_csv("demo-data.csv")
st.markdown("### 📋 Lead Queue & Manual Controls")

for index, row in leads_df.iterrows():
    name = row['Name']
    col1, col2, col3, col4 = st.columns([2, 2, 2, 2])
    col1.markdown(f"**{name}** ({row['Lead Priority']} Priority)")
    col2.caption(f"Source: {row['Source']}")
    status = "✅ Completed" if name in st.session_state.results else "⏳ Pending"
    col3.markdown(status)
    
    # Simulation Logic for this specific lead
    if col4.button(f"📞 Call {name}", key=f"btn_{name}", disabled=(name in st.session_state.results)):
        # 1. Thinking phase
        with st.spinner(f"AI Agent is initiating call to {name}..."):
            outcome, transcript = simulate_conversation(row)
        
        # 2. Sequential typing phase (inside a dedicated area)
        st.markdown(f"#### 🎙️ Live Session: {name}")
        live_placeholder = st.empty()
        accumulated_text = ""
        lines = transcript.split("\n")
        
        for line in lines:
            if line.strip():
                accumulated_text += line + "\n"
                # Type out effect
                live_placeholder.markdown(f'<div class="transcript-box">{accumulated_text.replace("\n", "<br>")}</div>', unsafe_allow_html=True)
                time.sleep(1.2) # User requested ~1s delay
        
        # 3. Save final state
        res_row = row.copy().to_dict()
        res_row.update(outcome)
        st.session_state.results[name] = res_row
        st.session_state.transcripts[name] = transcript
        st.rerun()

# 2. Outcome Summary Table
if st.session_state.results:
    st.markdown("---")
    st.markdown("### 📊 Live Outcome Summary")
    final_df = pd.DataFrame(list(st.session_state.results.values()))
    priority_map = {"High": 1, "Medium": 2, "Low": 3}
    final_df["rk"] = final_df["Lead Priority"].map(priority_map)
    final_df = final_df.sort_values(by="rk").drop(columns=["rk"])
    st.dataframe(final_df[["Name", "Lead Priority", "Interest Level", "Call Outcome", "Conversion Prob (%)", "Next Action"]], width="stretch")

    # 3. Transcripts History
    st.markdown("### 🎙️ Session History")
    for name in reversed(list(st.session_state.transcripts.keys())):
        with st.expander(f"View Conversation: {name}"):
            full_text = st.session_state.transcripts[name]
            v1, v2, _ = st.columns([1.5, 1, 8])
            if v1.button("🔊 Play Voice", key=f"play_{name}"): play_voice(full_text)
            if v2.button("⏹ Stop", key=f"stop_{name}"): stop_voice()
            st.markdown(f'<div class="transcript-box">{full_text.replace("\n", "<br>")}</div>', unsafe_allow_html=True)

st.markdown("---")
st.caption("Built with Vocalize AI Framework | Powered by Mistral AI")
