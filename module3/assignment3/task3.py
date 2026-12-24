# Name: Prachi | Module 3 Assignment 3 - Task 3: A single-question AI app that fails safely
# Provider/Model: Ollama (codellama:latest) via secrets.toml, with fixed-response fake fallback.
# Widgets & functions: st.title, st.text_area, st.slider, st.checkbox, st.button,
# st.spinner, st.write, st.caption, st.error, st.warning, st.secrets, requests.post.

import time

import requests
import streamlit as st

MODEL = "codellama:latest"
DEFAULT_BASE_URL = "http://localhost:11434/v1"


def get_secret(name, default=None):
    """Safely read a secret from .streamlit/secrets.toml without crashing if absent."""
    try:
        return st.secrets[name]
    except Exception:
        return default


def fake_model_call(question, temperature):
    """Fallback function returning a fixed answer and token count when no key is configured."""
    time.sleep(0.8)
    answer = (
        f"[Demo fallback response at temperature={temperature:.2f}] "
        f"Received your question: \"{question.strip()}\". "
        "Configure OLLAMA_API_KEY in .streamlit/secrets.toml to call the live model."
    )
    return answer, 42


def call_model(question, temperature, api_key, base_url, simulate_failure=False):
    """Call Ollama's OpenAI-compatible API, or use the fake fallback if no key is set."""
    if simulate_failure:
        raise RuntimeError("Simulated API outage: backend did not respond.")

    if not api_key:
        return fake_model_call(question, temperature)

    payload = {
        "model": MODEL,
        "messages": [{"role": "user", "content": question}],
        "temperature": temperature,
        "max_tokens": 150,
    }
    headers = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}
    resp = requests.post(f"{base_url}/chat/completions", json=payload, headers=headers, timeout=60)
    resp.raise_for_status()
    data = resp.json()
    text = data["choices"][0]["message"]["content"].strip()
    total_tokens = data.get("usage", {}).get("total_tokens", 0)
    return text, total_tokens


st.title("Task 3: Single-Question AI App")

api_key = get_secret("OLLAMA_API_KEY")
base_url = get_secret("OLLAMA_BASE_URL", DEFAULT_BASE_URL)
if not api_key:
    st.info("No key found in .streamlit/secrets.toml — running in safe demo fallback mode.")

question = st.text_area("Ask a question:", placeholder="e.g., Explain what an API is in two sentences.")
temperature = st.slider("Temperature", min_value=0.0, max_value=1.0, value=0.2, step=0.05)
simulate_fail = st.checkbox("Simulate failed call (test error handling)", value=False)

if st.button("Ask Model"):
    if not question.strip():
        st.warning("Please enter a question before submitting.")
    else:
        try:
            with st.spinner("Waiting for model response..."):
                answer, units_used = call_model(
                    question,
                    temperature,
                    api_key,
                    base_url,
                    simulate_failure=simulate_fail,
                )
        except Exception as err:
            st.error(f"Request failed safely (app did not crash): {err}")
        else:
            st.write(answer)
            st.caption(f"Total units (tokens) used: {units_used} | Model: {MODEL}")
