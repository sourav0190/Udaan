# Name: Sourav | Module 3 Assignment 2 - Task 5: One call path, several backends, plan for failure
# Provider: Ollama (local OpenAI-compatible HTTP API)
# Model: codellama:latest

import os
import random
import sys
import time

import requests

MAX_RETRIES = 3
BASE_BACKOFF = 0.4

# Single backend configuration structure — ask() uses the exact same code path for every entry.
BACKENDS_WORKING = [
    {
        "name": "ollama-primary",
        "url": "http://localhost:11434/v1/chat/completions",
        "key_env": "OLLAMA_API_KEY",
        "model": "codellama:latest",
    },
    {
        "name": "ollama-secondary",
        "url": "http://127.0.0.1:11434/v1/chat/completions",
        "key_env": "OLLAMA_API_KEY",
        "model": "codellama:latest",
    },
]

# Run 1 deliberately breaks the first backend (unreachable port) to verify retry + fallback.
BACKENDS_WITH_BROKEN = [
    {
        "name": "broken-primary",
        "url": "http://127.0.0.1:19999/v1/chat/completions",
        "key_env": "OLLAMA_API_KEY",
        "model": "codellama:latest",
    },
    BACKENDS_WORKING[0],
]


def classify_error(err):
    """Classify an error as retryable (transient network/5xx/429) or fatal (4xx client error)."""
    if isinstance(err, requests.exceptions.HTTPError) and err.response is not None:
        code = err.response.status_code
        if code in (429, 500, 502, 503, 504):
            return "retryable", f"HTTP {code} transient server/rate-limit error"
        return "non-retryable", f"HTTP {code} client/request error (bad auth or malformed payload)"
    if isinstance(err, (requests.exceptions.ConnectionError, requests.exceptions.Timeout)):
        return "retryable", f"{type(err).__name__}: unreachable or timed out"
    return "non-retryable", f"{type(err).__name__}: {err}"


def ask(question, backend):
    """Call any configured backend using one shared code path with backoff retries."""
    api_key = os.environ.get(backend["key_env"])
    if not api_key:
        raise ValueError(f"Missing env var {backend['key_env']} for backend '{backend['name']}'")

    payload = {
        "model": backend["model"],
        "messages": [{"role": "user", "content": question}],
        "temperature": 0.0,
        "max_tokens": 50,
    }
    headers = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}

    start = time.perf_counter()
    for attempt in range(1, MAX_RETRIES + 1):
        try:
            resp = requests.post(backend["url"], json=payload, headers=headers, timeout=60)
            resp.raise_for_status()
            data = resp.json()
            elapsed = round(time.perf_counter() - start, 2)
            usage = data.get("usage", {})
            return {
                "backend": backend["name"],
                "model": backend["model"],
                "text": data["choices"][0]["message"]["content"].strip().replace("\n", " "),
                "output_tokens": usage.get("completion_tokens", 0),
                "attempts": attempt,
                "elapsed_seconds": elapsed,
            }
        except Exception as err:
            kind, reason = classify_error(err)
            print(f"    [{backend['name']}] attempt {attempt}/{MAX_RETRIES} failed -> {kind}: {reason}")
            if kind != "retryable" or attempt == MAX_RETRIES:
                raise
            wait = BASE_BACKOFF * (2 ** (attempt - 1)) + random.uniform(0.05, 0.25)
            print(f"    backing off for {wait:.2f}s before retry...")
            time.sleep(wait)


def ask_with_fallback(question, backends):
    """Try each backend in order and return the first successful result."""
    last_err = None
    for backend in backends:
        try:
            return ask(question, backend)
        except Exception as err:
            last_err = err
            print(f"  -> Backend '{backend['name']}' exhausted, falling back to next backend...")
    raise RuntimeError(f"All backends failed. Last error: {last_err}")


def main():
    """Demonstrate (1) retry + fallback with a broken primary and (2) comparison table across working backends."""
    if not os.environ.get("OLLAMA_API_KEY"):
        print("Missing environment variable: OLLAMA_API_KEY. Set it before running.")
        sys.exit(1)

    random.seed(42)
    question = "Give a one-sentence definition of recursion."

    print("=== RUN 1: FIRST BACKEND DELIBERATELY BROKEN (RETRY + FALLBACK) ===")
    result = ask_with_fallback(question, BACKENDS_WITH_BROKEN)
    print(f"Answered by : {result['backend']} ({result['model']})")
    print(f"Attempts    : {result['attempts']} | Elapsed: {result['elapsed_seconds']} s")
    print(f"Response    : {result['text']}\n")

    print("=== RUN 2: ALL WORKING BACKENDS COMPARISON TABLE ===")
    rows = [ask(question, backend) for backend in BACKENDS_WORKING]
    print(f"{'BACKEND':<20}{'MODEL':<20}{'OUT_TOK':>8}{'TIME(s)':>9}")
    print("-" * 57)
    for r in rows:
        print(f"{r['backend']:<20}{r['model']:<20}{r['output_tokens']:>8}{r['elapsed_seconds']:>9.2f}")


if __name__ == "__main__":
    main()

# ---------------------------------------------------------------------------
# Written Answers:
# 1. What to change to add a third backend, and why the list should stay short:
#    Only add one new dictionary entry (name, url, key_env, model) to the backends
#    list—ask() does not change at all. Keeping the fallback list short (2-3) avoids
#    long cascading timeouts when there is a real outage and keeps responses predictable
#    across models with similar capability and pricing.
#
# 2. Which failures must never be retried, and what happens if they are:
#    Client errors such as HTTP 400 (malformed payload), 401/403 (bad/missing API key),
#    and 404 (wrong URL/model) will fail identically every time. Retrying them wastes
#    time, clutters logs, risks account lockouts or abuse flags, and delays falling
#    back to a healthy backend.
