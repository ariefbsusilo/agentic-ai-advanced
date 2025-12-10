"""
app.py: Streamlit dashboard template for Agentic AI Advanced
"""
import streamlit as st
from agents.main_agent import MainAgent
from agents.memory import AgentMemory

st.title("Agentic AI Dashboard")

if 'memory' not in st.session_state:
    st.session_state['memory'] = AgentMemory()
if 'agent' not in st.session_state:
    st.session_state['agent'] = MainAgent(memory=st.session_state['memory'])

instruction = st.text_input("Give instruction to the agent:")
run_btn = st.button("Run Agent")

if run_btn and instruction:
    result = st.session_state['agent'].run(instruction)
    st.write(f"Agent result: {result}")

st.subheader("Agent Memory")
st.write(st.session_state['memory'].retrieve())
