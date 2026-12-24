# Name: Sourav | Module 3 Assignment 2 - Task 4: Meter every call the program makes
# Provider: Ollama (local OpenAI-compatible HTTP API)
# Model(s): codellama:latest (metered under two rate-card tiers to compare costs since
#           only one model weight is installed locally)

import csv
import os
import sys
import time
from collections import defaultdict
from datetime import datetime

import requests
import tiktoken

API_BASE = os.environ.get("OLLAMA_BASE_URL", "http://localhost:11434/v1")
API_KEY = os.environ.get("OLLAMA_API_KEY")
CSV_FILE = "usage_log.csv"
ENCODER = tiktoken.get_encoding("cl100k_base")

if not API_KEY:
    print("Missing environment variable: OLLAMA_API_KEY. Set it before running.")
    sys.exit(1)

# Single configuration block for input/output rates (USD per 1,000 tokens).
RATES = {
    "codellama-standard": {"model": "codellama:latest", "input": 0.15, "output": 0.60},
    "codellama-economy": {"model": "codellama:latest", "input": 0.05, "output": 0.15},
}

SYSTEM_PROMPT = "You are a concise assistant. Keep answers brief and accurate."


def estimate_tokens(messages):
    """Estimate prompt token count locally using tiktoken cl100k_base."""
    text = "\n".join(f"{m['role']}: {m['content']}" for m in messages)
    return len(ENCODER.encode(text))


def log_usage(row):
    """Append one request telemetry row to usage_log.csv, writing header if new."""
    file_exists = os.path.exists(CSV_FILE)
    fieldnames = ["timestamp", "profile", "model", "est_input_tokens", "input_tokens", "output_tokens", "elapsed_seconds", "cost_usd"]
    with open(CSV_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        if not file_exists:
            writer.writeheader()
        writer.writerow(row)


def metered_ask(profile, prompt, max_tokens=80):
    """Estimate input tokens, call the API, compute cost, log to CSV, and compare counts."""
    cfg = RATES[profile]
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": prompt},
    ]
    est_in = estimate_tokens(messages)
    payload = {
        "model": cfg["model"],
        "messages": messages,
        "temperature": 0.0,
        "max_tokens": max_tokens,
    }
    headers = {"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}
    start = time.perf_counter()
    resp = requests.post(f"{API_BASE}/chat/completions", json=payload, headers=headers, timeout=120)
    resp.raise_for_status()
    elapsed = round(time.perf_counter() - start, 2)
    data = resp.json()

    usage = data.get("usage", {})
    actual_in = usage.get("prompt_tokens", 0)
    actual_out = usage.get("completion_tokens", 0)
    cost = (actual_in / 1000) * cfg["input"] + (actual_out / 1000) * cfg["output"]

    row = {
        "timestamp": datetime.now().isoformat(timespec="seconds"),
        "profile": profile,
        "model": cfg["model"],
        "est_input_tokens": est_in,
        "input_tokens": actual_in,
        "output_tokens": actual_out,
        "elapsed_seconds": elapsed,
        "cost_usd": round(cost, 6),
    }
    log_usage(row)
    diff = actual_in - est_in
    print(
        f"[{profile:<18}] est_in={est_in:>4} | reported_in={actual_in:>4} | diff={diff:+d} "
        f"| out={actual_out:>3} | time={elapsed:>5.2f}s | cost=${cost:.6f}"
    )


def summarize_csv():
    """Read usage_log.csv from disk and print total cost, runtime, call count, and breakdown."""
    total_calls = 0
    total_cost = 0.0
    total_time = 0.0
    by_profile = defaultdict(lambda: {"calls": 0, "in": 0, "out": 0, "cost": 0.0, "time": 0.0})

    with open(CSV_FILE, "r", newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            total_calls += 1
            c = float(row["cost_usd"])
            t = float(row["elapsed_seconds"])
            total_cost += c
            total_time += t
            bucket = by_profile[row["profile"]]
            bucket["calls"] += 1
            bucket["in"] += int(row["input_tokens"])
            bucket["out"] += int(row["output_tokens"])
            bucket["cost"] += c
            bucket["time"] += t

    print("\n=== SUMMARY READ FROM usage_log.csv ===")
    print(f"Total calls        : {total_calls}")
    print(f"Total elapsed time : {total_time:.2f} s")
    print(f"Total computed cost: ${total_cost:.6f} USD")
    print("\nPer-profile / model breakdown:")
    for prof, stats in by_profile.items():
        print(
            f"  {prof:<20} calls={stats['calls']} | in={stats['in']} | out={stats['out']} "
            f"| time={stats['time']:.2f}s | cost=${stats['cost']:.6f}"
        )


def main():
    """Make 6 metered calls across two pricing profiles (including one long prompt) and summarize."""
    if os.path.exists(CSV_FILE):
        os.remove(CSV_FILE)  # Start clean so this run's usage_log.csv matches the console output

    long_prompt = (
        "Summarize the three most important best practices from this paragraph in two sentences: "
        + (
            "Reliable LLM applications keep prompts versioned, cap output lengths explicitly, "
            "cache repeated queries, validate structured outputs with strict schemas, and log "
            "token usage on every request so unexpected cost spikes are caught immediately. "
        ) * 5
    )

    calls = [
        ("codellama-standard", "Define an API in one sentence."),
        ("codellama-economy", "Define an API in one sentence."),
        ("codellama-standard", "List three HTTP status codes and their meanings."),
        ("codellama-economy", "List three HTTP status codes and their meanings."),
        ("codellama-standard", long_prompt),
        ("codellama-economy", long_prompt),
    ]

    print("=== METERED API CALLS ===")
    for profile, prompt in calls:
        metered_ask(profile, prompt, max_tokens=70)

    summarize_csv()


if __name__ == "__main__":
    main()

# ---------------------------------------------------------------------------
# Written Answers:
# 1. Why the local tiktoken estimate and provider-reported count disagreed:
#    tiktoken uses the cl100k_base vocabulary, whereas CodeLlama uses SentencePiece
#    (Llama tokenizer) and also wraps messages with special chat template tokens
#    ([INST], <<SYS>>, etc.). Both tokenizer mismatch and chat framing add tokens
#    that a raw cl100k_base count over the plain text cannot see exactly.
#
# 2. Three changes that would cut spend the most (in order of expected saving):
#    (a) Route simple/short tasks to the lower-cost tier/smaller model instead of
#        always calling the most expensive one.
#    (b) Cache identical prompt/response pairs and trim/summarize long repeated context.
#    (c) Tighten max_tokens and instruct concise output so unnecessary output tokens
#        (usually 3-4x pricier than input tokens) are not generated.
