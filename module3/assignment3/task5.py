# Name: Sourav | Module 3 Assignment 3 - Task 5: Cache expensive work and hold shared state
# Provider/Model: No LLM call required (Streamlit caching & state management).
# Widgets & functions: st.title, st.subheader, st.number_input, st.button, st.metric,
# st.write, st.info, st.chat_input, st.cache_data, st.cache_resource, st.session_state.

import time

import streamlit as st

st.title("Task 5: Caching, Shared State & Chat History Fix")


@st.cache_data(ttl=60)
def expensive_square(number):
    """Simulate a slow 2.5-second computation and cache results per input for 60 seconds."""
    time.sleep(2.5)
    return number * number


@st.cache_resource
def get_shared_counter():
    """Create a single shared mutable dictionary reused across all script reruns."""
    return {"runs": 0}


shared = get_shared_counter()
shared["runs"] += 1

st.subheader("1. Cached Slow Computation")
value = st.number_input("Enter a number to square:", value=12, step=1)
if st.button("Compute square"):
    start = time.perf_counter()
    result = expensive_square(value)
    elapsed = time.perf_counter() - start
    st.metric("Result", result)
    st.write(f"Elapsed time: **{elapsed:.4f} s** (repeat the same number to see caching speedup!)")

if st.button("Clear cached results"):
    st.cache_data.clear()
    st.info("Data cache cleared. Next computation will run the slow function again.")

st.subheader("2. Shared Resource Counter")
st.metric("Total script runs (shared @st.cache_resource)", shared["runs"])

st.divider()
st.subheader("3. Fixed Chat History Snippet")
# Why the original snippet lost earlier messages:
# `msgs = []` was recreated as a brand-new empty list on every Streamlit rerun, so only
# the single latest prompt was ever present when the loop ran. Moving the list into
# `st.session_state["fixed_msgs"]` preserves every earlier message across reruns.
if "fixed_msgs" not in st.session_state:
    st.session_state["fixed_msgs"] = []

if prompt := st.chat_input("Ask..."):
    st.session_state["fixed_msgs"].append(prompt)

for msg in st.session_state["fixed_msgs"]:
    st.write(msg)
