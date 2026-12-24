# Name: Sourav | Module 3 Assignment 2 - Task 3: Carry the conversation yourself
# Provider: Ollama (local OpenAI-compatible HTTP API with SSE streaming)
# Model: codellama:latest

import json
import os
import sys

import requests

API_BASE = os.environ.get("OLLAMA_BASE_URL", "http://localhost:11434/v1")
API_KEY = os.environ.get("OLLAMA_API_KEY")
MODEL = "codellama:latest"
SYSTEM_MSG = {"role": "system", "content": "You are a concise, helpful Python tutor. Reply in 1-2 short sentences."}
MAX_EXCHANGES = 6  # Keep at most the last 6 user+assistant pairs (12 messages) after system.

if not API_KEY:
    print("Missing environment variable: OLLAMA_API_KEY. Set it before running.")
    sys.exit(1)


def trim_history(history):
    """Keep the system message plus only the last MAX_EXCHANGES user/assistant pairs."""
    max_non_system = MAX_EXCHANGES * 2
    if len(history) - 1 > max_non_system:
        return [history[0]] + history[-max_non_system:]
    return history


def stream_reply(messages):
    """Send full message history with streaming enabled and print tokens progressively."""
    payload = {
        "model": MODEL,
        "messages": messages,
        "temperature": 0.2,
        "max_tokens": 80,
        "stream": True,
        "stream_options": {"include_usage": True},
    }
    headers = {"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}
    chunks = []
    prompt_tokens = 0
    completion_tokens = 0

    with requests.post(f"{API_BASE}/chat/completions", json=payload, headers=headers, stream=True, timeout=120) as resp:
        resp.raise_for_status()
        for raw_line in resp.iter_lines(decode_unicode=True):
            if not raw_line or not raw_line.startswith("data: "):
                continue
            body = raw_line[6:].strip()
            if body == "[DONE]":
                break
            event = json.loads(body)
            if event.get("usage"):
                prompt_tokens = event["usage"].get("prompt_tokens", prompt_tokens)
                completion_tokens = event["usage"].get("completion_tokens", completion_tokens)
            choices = event.get("choices", [])
            if choices:
                delta = choices[0].get("delta", {}).get("content", "")
                if delta:
                    print(delta, end="", flush=True)
                    chunks.append(delta)

    print()
    return "".join(chunks).strip(), prompt_tokens, completion_tokens


def run_chat(scripted_inputs=None):
    """Run an interactive (or scripted, for transcript capture) multi-turn chat loop."""
    history = [SYSTEM_MSG.copy()]
    turns = 0
    total_prompt_tokens = 0
    total_completion_tokens = 0

    iterator = iter(scripted_inputs) if scripted_inputs is not None else None
    while True:
        if iterator is not None:
            try:
                user_text = next(iterator)
            except StopIteration:
                break
            print(f"\nYou> {user_text}")
        else:
            user_text = input("\nYou> ").strip()

        if user_text == "/exit":
            print("Exiting chat.")
            break
        if user_text == "/reset":
            history = [SYSTEM_MSG.copy()]
            turns = 0
            print("Conversation history cleared (system prompt kept).")
            continue
        if user_text == "/history":
            print(f"--- Stored history ({len(history)} messages) ---")
            for idx, msg in enumerate(history):
                preview = msg["content"].replace("\n", " ")[:80]
                print(f"  {idx}: [{msg['role']}] {preview}")
            continue
        if user_text == "/stats":
            print(
                f"--- Stats --- turns={turns} | stored_msgs={len(history)} "
                f"| total_sent_tokens={total_prompt_tokens} | total_received_tokens={total_completion_tokens}"
            )
            continue

        history.append({"role": "user", "content": user_text})
        history = trim_history(history)
        print("Assistant> ", end="", flush=True)
        reply, in_tok, out_tok = stream_reply(history)
        history.append({"role": "assistant", "content": reply})
        history = trim_history(history)

        turns += 1
        total_prompt_tokens += in_tok
        total_completion_tokens += out_tok
        print(
            f"[Turn {turns}] sent_tokens={in_tok} | received_tokens={out_tok} "
            f"| stored_msgs={len(history)} (cap={MAX_EXCHANGES * 2 + 1})"
        )


if __name__ == "__main__":
    # When --demo is passed, run a scripted 9-turn session so output_task3.txt captures the cap kicking in.
    if "--demo" in sys.argv:
        demo_turns = [
            "What is a Python list?",
            "How is a tuple different from a list?",
            "Give a one-line example of a dict.",
            "What does len() return?",
            "How do I add an item to a list?",
            "What is a set used for?",
            "Explain break in a loop in one sentence.",
            "What does continue do in a loop?",
            "Name one benefit of using functions.",
            "/stats",
            "/history",
            "/exit",
        ]
        run_chat(demo_turns)
    else:
        print("Commands: /exit, /history, /reset, /stats")
        run_chat()

# ---------------------------------------------------------------------------
# Written Answers:
# 1. Where the cost of a long conversation comes from (referencing per-turn figures):
#    Because the API is stateless, every turn resends the entire stored history.
#    In the transcript above, sent_tokens climbs steadily from Turn 1 through Turn 6
#    as each Q&A pair accumulates, then plateaus once the 6-exchange cap (13 stored
#    messages: 1 system + 12 chat) drops the oldest exchange before resending.
#
# 2. Alternative to dropping the oldest exchanges, and when to prefer it:
#    Rolling summarization—asking the model to condense older turns into a short
#    memory summary while keeping the latest few turns verbatim—preserves key facts
#    (like user goals or names) without blowing up token counts. Prefer it for
#    long-running support or tutoring sessions where early context still matters.
