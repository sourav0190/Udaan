# Name: Sourav | Module 3 Assignment 3 - Task 1: Make a value survive across clicks
# Provider/Model: No LLM call required for this task (Streamlit state management only).
# Widgets & functions: st.title, st.metric, st.write, st.columns, st.button, st.session_state.

import streamlit as st

# Why the original snippet stayed stuck at 1:
# Streamlit reruns the entire script from top to bottom on every click, so `count = 0`
# wiped out the previous value before `if st.button("Add one")` ran. Storing the counter
# in `st.session_state` preserves its value across reruns so it counts 1, 2, 3, ...

st.title("Task 1: Persistent Click Counter")

# Initialize the counter in session_state only once per browser session.
if "count" not in st.session_state:
    st.session_state["count"] = 0

col1, col2 = st.columns(2)
with col1:
    if st.button("Add one", use_container_width=True):
        st.session_state["count"] += 1
with col2:
    if st.button("Reset", use_container_width=True):
        st.session_state["count"] = 0

st.metric("Current Count", st.session_state["count"])
st.write("Count is", st.session_state["count"])
