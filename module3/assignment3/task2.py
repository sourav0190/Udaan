# Name: Sourav | Module 3 Assignment 3 - Task 2: Build a settings panel with widgets and layout
# Provider/Model: No LLM call required (displays selectable models including codellama:latest).
# Widgets & functions: st.title, st.sidebar, st.selectbox, st.slider, st.toggle,
# st.number_input, st.columns, st.metric, st.warning, st.success, st.info.

import streamlit as st

st.title("Task 2: AI Model Settings Panel")

# Left sidebar holding all four model controls
with st.sidebar:
    st.header("Model Controls")
    model = st.selectbox(
        "Model",
        options=["codellama:latest", "gpt-4o-mini", "claude-3-5-sonnet", "gemini-2.0-flash"],
        index=0,
    )
    temperature = st.slider(
        "Temperature",
        min_value=0.0,
        max_value=1.0,
        value=0.4,
        step=0.05,
    )
    streaming = st.toggle("Enable streaming", value=True)
    max_length = st.number_input(
        "Maximum length (tokens)",
        min_value=16,
        max_value=4096,
        value=512,
        step=32,
    )

# Main area split into two side-by-side columns updating live
st.subheader("Live Configuration Summary")
left_col, right_col = st.columns(2)

with left_col:
    st.metric("Chosen Model", model)
    st.metric("Temperature", f"{temperature:.2f}")

with right_col:
    st.metric("Streaming", "ON" if streaming else "OFF")
    st.metric("Max Length (tokens)", int(max_length))

# Reactive status banners based on the current settings
if temperature > 0.8:
    st.warning("High temperature (> 0.8): replies will be more creative and less predictable.")
elif temperature == 0.0:
    st.info("Temperature is 0.0: replies will be maximally deterministic and repeatable.")
else:
    st.success("Balanced temperature: good mix of accuracy and natural phrasing.")
