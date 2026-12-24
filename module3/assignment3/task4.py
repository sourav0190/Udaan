# Name: Sourav | Module 3 Assignment 3 - Task 4: A complete chat app with memory
# Provider/Model: Ollama (codellama:latest) via secrets.toml, with streaming fake fallback.
# Widgets & functions: st.title, st.sidebar, st.button, st.chat_message, st.chat_input,
# st.write_stream, st.markdown, st.error, st.session_state, st.secrets, st.rerun.

import json
import time

import requests
import streamlit as st

MODEL = "codellama:latest"
DEFAULT_BASE_URL = "http://localhost:11434/v1"
SYSTEM_MESSAGE = {
    "role": "system",
    "content": "You are a helpful, concise Python tutor. Answer clearly in 2-3 sentences.",
}


def get_secret(name, default=None):
    """Safely read a secret from .streamlit/secrets.toml without crashing if absent."""
    try:
        return st.secrets[name]
    except Exception:
        return default


def stream_fake_reply(messages):
    """Stream a deterministic fallback reply word by word when no API key is configured."""
    last_user = messages[-1]["content"]
    turns_so_far = sum(1 for m in messages if m["role"] == "user")
    text = (
        f"[Demo fallback — turn {turns_so_far}] "
        f"I received the full history ({len(messages)} messages including system prompt). "
        f"Your latest message was: \"{last_user}\"."
    )
    for word in text.split(" "):
        yield word + " "
        time.sleep(0.02)


def stream_model_reply(messages, api_key, base_url):
    """Stream the assistant's reply progressively from Ollama's chat completions endpoint."""
    if not api_key:
        yield from stream_fake_reply(messages)
        return

    payload = {
        "model": MODEL,
        "messages": messages,
        "temperature": 0.2,
        "max_tokens": 180,
        "stream": True,
    }
    headers = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}
    with requests.post(f"{base_url}/chat/completions", json=payload, headers=headers, stream=True, timeout=60) as resp:
        resp.raise_for_status()
        for raw_line in resp.iter_lines(decode_unicode=True):
            if not raw_line or not raw_line.startswith("data: "):
                continue
            body = raw_line[6:].strip()
            if body == "[DONE]":
                break
            event = json.loads(body)
            choices = event.get("choices", [])
            if choices:
                delta = choices[0].get("delta", {}).get("content", "")
                if delta:
                    yield delta


st.title("Task 4: Chat App with Memory")

api_key = get_secret("OLLAMA_API_KEY")
base_url = get_secret("OLLAMA_BASE_URL", DEFAULT_BASE_URL)

# Initialize conversation history starting with the system message.
if "messages" not in st.session_state:
    st.session_state["messages"] = [SYSTEM_MESSAGE.copy()]

with st.sidebar:
    st.header("Conversation")
    if st.button("Clear conversation", use_container_width=True):
        st.session_state["messages"] = [SYSTEM_MESSAGE.copy()]
        st.rerun()
    st.caption(f"Stored messages: {len(st.session_state['messages'])} (includes system)")
    if not api_key:
        st.info("Running in demo streaming mode (no .streamlit/secrets.toml key set).")

# Redraw all user and assistant chat bubbles on every rerun.
for msg in st.session_state["messages"]:
    if msg["role"] == "system":
        continue
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Bottom-pinned chat input box
if prompt := st.chat_input("Ask the Python tutor..."):
    st.session_state["messages"].append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        try:
            full_reply = st.write_stream(
                stream_model_reply(st.session_state["messages"], api_key, base_url)
            )
        except Exception as err:
            st.error(f"Model call failed: {err}")
        else:
            st.session_state["messages"].append({"role": "assistant", "content": str(full_reply)})
