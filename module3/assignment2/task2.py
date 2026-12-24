# Name: Sourav | Module 3 Assignment 2 - Task 2: Chart the effect of generation settings
# Provider: Ollama (local OpenAI-compatible HTTP API)
# Model: codellama:latest

import os
import sys

import requests

API_BASE = os.environ.get("OLLAMA_BASE_URL", "http://localhost:11434/v1")
API_KEY = os.environ.get("OLLAMA_API_KEY")
MODEL = "codellama:latest"

if not API_KEY:
    print("Missing environment variable: OLLAMA_API_KEY. Set it before running.")
    sys.exit(1)

FIXED_PROMPT = "Give me one creative product name for a portable solar phone charger. Reply with one short line only."
TRUNCATION_PROMPT = "Write a detailed step-by-step history of the Internet from 1969 to today."
TEMPERATURES = [0.0, 0.7, 1.2]


def call_chat(prompt, temperature, max_tokens=40):
    """Send a single request and return text, completion token count, and finish reason."""
    payload = {
        "model": MODEL,
        "messages": [{"role": "user", "content": prompt}],
        "temperature": temperature,
        "max_tokens": max_tokens,
    }
    headers = {"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}
    resp = requests.post(f"{API_BASE}/chat/completions", json=payload, headers=headers, timeout=120)
    resp.raise_for_status()
    data = resp.json()
    choice = data["choices"][0]
    usage = data.get("usage", {})
    return {
        "text": choice["message"]["content"].strip().replace("\n", " "),
        "output_tokens": usage.get("completion_tokens", 0),
        "finish_reason": choice.get("finish_reason"),
    }


def main():
    """Run 3 calls at each temperature, summarize results, and demonstrate truncation detection."""
    print(f"Prompt (fixed): {FIXED_PROMPT}\n")
    print(f"{'TEMP':<8}{'RUN':<6}{'OUT_TOK':>8}  {'FIRST 60 CHARACTERS'}")
    print("-" * 85)

    summaries = []
    for temp in TEMPERATURES:
        runs = []
        for run_num in range(1, 4):
            res = call_chat(FIXED_PROMPT, temperature=temp, max_tokens=30)
            runs.append(res)
            preview = res["text"][:60]
            print(f"{temp:<8.1f}{run_num:<6}{res['output_tokens']:>8}  {preview}")
        distinct_count = len({r["text"] for r in runs})
        avg_tokens = sum(r["output_tokens"] for r in runs) / len(runs)
        summaries.append((temp, distinct_count, avg_tokens))

    print("\n=== SUMMARY BY TEMPERATURE ===")
    for temp, distinct_count, avg_tokens in summaries:
        print(f"temperature = {temp:<4.1f} | distinct responses: {distinct_count}/3 | avg output tokens: {avg_tokens:.2f}")

    # Section 2: Force truncation with max_tokens=20 and detect via finish_reason metadata.
    print("\n=== TRUNCATION DETECTION (max_tokens=20) ===")
    trunc = call_chat(TRUNCATION_PROMPT, temperature=0.0, max_tokens=20)
    print(f"Prompt       : {TRUNCATION_PROMPT}")
    print(f"Response     : {trunc['text']}")
    print(f"Output tokens: {trunc['output_tokens']}")
    print(f"finish_reason: {trunc['finish_reason']}")
    if trunc["finish_reason"] == "length":
        print("DETECTED: Response was cut short because it hit the max_tokens limit (not by text inspection).")
    else:
        print(f"NOT TRUNCATED: Finished normally with reason '{trunc['finish_reason']}'.")


if __name__ == "__main__":
    main()

# ---------------------------------------------------------------------------
# Written Answers:
# 1. Settings from the table:
#    - Pulling fields out of a document: temperature = 0.0, because it produced
#      identical, deterministic output across all three runs with zero drift.
#    - Naming a product: temperature = 0.7 (or 1.2 for bolder ideas), because it
#      yielded multiple distinct creative candidates while staying coherent.
#
# 2. Why temperature and top_p should not be tuned at the same time:
#    Both dials alter which candidate tokens get sampled next, so adjusting them
#    simultaneously causes compounding, hard-to-diagnose changes. Keeping one
#    fixed while sweeping the other cleanly isolates each dial's effect.
