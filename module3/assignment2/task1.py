# Name: Sourav | Module 3 Assignment 2 - Task 1: Make one call and account for everything
# Provider: Ollama (local OpenAI-compatible HTTP API)
# Model(s): codellama:latest (primary local model; second comparison profile uses the same local
#           codellama:latest weights with a tighter token budget/temp since only one model is installed)

import os
import sys
import time

import requests

API_BASE = os.environ.get("OLLAMA_BASE_URL", "http://localhost:11434/v1")
API_KEY_ENV = "OLLAMA_API_KEY"
QUESTION = "Explain what a token is to a new developer, in under 60 words."

# Read credential from environment; exit cleanly instead of raising a traceback if absent.
API_KEY = os.environ.get(API_KEY_ENV)
if not API_KEY:
    print(f"Missing environment variable: {API_KEY_ENV}. Set it before running (e.g., OLLAMA_API_KEY=ollama).")
    sys.exit(1)

SYSTEM_PROMPT = "You are a concise, clear technical tutor for beginner software developers."


def ask(question, model, temperature=0.2, max_tokens=120):
    """Send one chat completion request and return text, token counts, and elapsed seconds."""
    payload = {
        "model": model,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": question},
        ],
        # Low temperature (0.2) keeps technical explanations accurate and repeatable.
        "temperature": temperature,
        # Cap at 120 tokens so a under-60-word explanation finishes comfortably without rambling.
        "max_tokens": max_tokens,
    }
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
    }
    start = time.perf_counter()
    resp = requests.post(f"{API_BASE}/chat/completions", json=payload, headers=headers, timeout=120)
    resp.raise_for_status()
    elapsed = round(time.perf_counter() - start, 2)
    data = resp.json()

    usage = data.get("usage", {})
    text = data["choices"][0]["message"]["content"].strip()
    return {
        "model": model,
        "text": text,
        "input_tokens": usage.get("prompt_tokens", 0),
        "output_tokens": usage.get("completion_tokens", 0),
        "total_tokens": usage.get("total_tokens", 0),
        "elapsed_seconds": elapsed,
    }


def main():
    """Run the same question against two comparison profiles and display counts side by side."""
    # Note: Only codellama:latest is downloaded locally, so Profile B compares a tighter configuration.
    runs = [
        ("Profile A (codellama:latest, temp=0.2, max=120)", "codellama:latest", 0.2, 120),
        ("Profile B (codellama:latest, temp=0.0, max=80)", "codellama:latest", 0.0, 80),
    ]

    results = []
    for label, model_name, temp, max_tok in runs:
        print(f"=== {label} ===")
        result = ask(QUESTION, model_name, temperature=temp, max_tokens=max_tok)
        results.append((label, result))
        print(result["text"])
        print(f"Input tokens : {result['input_tokens']}")
        print(f"Output tokens: {result['output_tokens']}")
        print(f"Total tokens : {result['total_tokens']}")
        print(f"Elapsed time : {result['elapsed_seconds']} s\n")

    print("=== SIDE-BY-SIDE COMPARISON ===")
    print(f"{'PROFILE':<48}{'IN':>5}{'OUT':>6}{'TOTAL':>7}{'TIME(s)':>9}")
    print("-" * 75)
    for label, r in results:
        print(f"{label:<48}{r['input_tokens']:>5}{r['output_tokens']:>6}{r['total_tokens']:>7}{r['elapsed_seconds']:>9.2f}")


if __name__ == "__main__":
    main()

# ---------------------------------------------------------------------------
# Written Answers:
# 1. Exact field path walked to reach the generated text:
#    data["choices"][0]["message"]["content"]
#    On Anthropic's Messages API, the path differs: data["content"][0]["text"]
#    (and usage keys are input_tokens / output_tokens rather than prompt_tokens /
#    completion_tokens). On Google Gemini's generateContent API, it is
#    data["candidates"][0]["content"]["parts"][0]["text"].
#
# 2. Lines that would have to change to switch providers completely (e.g., to Anthropic):
#    - API_BASE (new provider endpoint URL) and API_KEY_ENV (e.g., ANTHROPIC_API_KEY)
#    - headers (x-api-key and anthropic-version instead of Authorization: Bearer)
#    - payload structure (top-level "system" field instead of system role message)
#    - response parsing lines for text and usage fields
#    - model name strings inside main()
