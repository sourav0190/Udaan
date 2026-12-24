# Name: Prachi | Module 4 Assignment 2 - Task 4: Score your own pipeline and route failures
# Generator: Loaded from Task 3's eval_dataset.json (pipeline is NOT re-run)
# Judge model: Ollama codellama:latest (LLM-as-a-judge)

import json
import os
import re
import time

import requests

OLLAMA_CHAT_URL = "http://localhost:11434/api/chat"
JUDGE_MODEL = "codellama:latest"
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
EVAL_PATH = os.path.join(BASE_DIR, "eval_dataset.json")

THRESHOLD = 0.70
judge_calls = 0


def judge_score(prompt):
    """Call local Ollama judge model, count calls, and return a score in [0.0, 1.0]."""
    global judge_calls
    judge_calls += 1
    resp = requests.post(
        OLLAMA_CHAT_URL,
        json={
            "model": JUDGE_MODEL,
            "messages": [
                {
                    "role": "system",
                    "content": "You are a strict RAG evaluator. Reply with ONLY a single decimal number between 0.0 and 1.0.",
                },
                {"role": "user", "content": prompt},
            ],
            "stream": False,
            "options": {"temperature": 0.0, "num_predict": 12},
        },
        timeout=120,
    )
    resp.raise_for_status()
    raw = resp.json()["message"]["content"].strip()
    match = re.search(r"(?:1\.0+|0?\.\d+|1|0)", raw)
    return max(0.0, min(1.0, float(match.group(0)))) if match else 0.0


def evaluate_all(dataset):
    """Score all rows in eval_dataset.json across all four RAG evaluation metrics."""
    results = []
    n = len(dataset["question"])
    for i in range(n):
        q = dataset["question"][i]
        a = dataset["answer"][i]
        ctx_list = dataset["contexts"][i]
        gt = dataset["ground_truth"][i]
        ctx_text = "\n".join(f"- {c}" for c in ctx_list)

        faith = judge_score(
            f"Rate FAITHFULNESS (0.0 to 1.0): Are ALL claims in the answer supported by the contexts?\n"
            f"Contexts:\n{ctx_text}\n\nAnswer: {a}\n\nScore:"
        )
        relev = judge_score(
            f"Rate ANSWER RELEVANCY (0.0 to 1.0): Does the answer directly address the question (or properly abstain if unanswerable)?\n"
            f"Question: {q}\nAnswer: {a}\n\nScore:"
        )
        prec = judge_score(
            f"Rate CONTEXT PRECISION (0.0 to 1.0): What fraction of the retrieved contexts are helpful for answering the question?\n"
            f"Question: {q}\nContexts:\n{ctx_text}\n\nScore:"
        )
        recall = judge_score(
            f"Rate CONTEXT RECALL (0.0 to 1.0): Do the contexts contain all facts needed to match the ground truth?\n"
            f"Ground truth: {gt}\nContexts:\n{ctx_text}\n\nScore:"
        )
        # Combined score: equal-weight mean of all 4 metrics so retrieval & generation count equally.
        combined = (faith + relev + prec + recall) / 4.0
        results.append({
            "idx": i + 1,
            "question": q,
            "faithfulness": faith,
            "answer_relevancy": relev,
            "context_precision": prec,
            "context_recall": recall,
            "combined": combined,
        })
    return results


def diagnose(row):
    """Route any flagged row to the responsible RAG pipeline stage."""
    low_faith = row["faithfulness"] < THRESHOLD
    low_relev = row["answer_relevancy"] < THRESHOLD
    low_prec = row["context_precision"] < THRESHOLD
    low_rec = row["context_recall"] < THRESHOLD

    if low_rec:
        return "RETRIEVAL FAULT (missing required context for ground truth)"
    if low_faith:
        return "GENERATION FAULT (ungrounded / hallucinated claim)"
    if low_relev and not low_faith:
        return "GENERATION FAULT (grounded, but missed the actual question)"
    if low_prec:
        return "RETRIEVAL FAULT (noisy extra chunks pulled in; lower k)"
    return "OK"


def main():
    """Load eval_dataset.json, score all rows once, flag faults, rank worst->best, print timing."""
    with open(EVAL_PATH, encoding="utf-8") as f:
        dataset = json.load(f)

    t0 = time.perf_counter()
    rows = evaluate_all(dataset)
    elapsed = time.perf_counter() - t0

    print(f"Threshold: {THRESHOLD:.2f}\n")
    print(f"{'ROW':<5}{'FAITH':>7}{'RELEV':>7}{'PREC':>7}{'RECALL':>8}{'MEAN':>7}  QUESTION")
    print("-" * 90)
    for r in rows:
        print(
            f"Q{r['idx']:<4}{r['faithfulness']:>7.2f}{r['answer_relevancy']:>7.2f}"
            f"{r['context_precision']:>7.2f}{r['context_recall']:>8.2f}{r['combined']:>7.2f}  {r['question'][:45]}"
        )

    means = {
        m: sum(r[m] for r in rows) / len(rows)
        for m in ("faithfulness", "answer_relevancy", "context_precision", "context_recall")
    }
    print("-" * 90)
    print(
        f"{'MEAN':<5}{means['faithfulness']:>7.2f}{means['answer_relevancy']:>7.2f}"
        f"{means['context_precision']:>7.2f}{means['context_recall']:>8.2f}"
        f"{sum(means.values()) / 4:>7.2f}"
    )

    print("\n=== FLAGGED ROWS & STAGE VERDICTS ===")
    flagged = [r for r in rows if min(r["faithfulness"], r["answer_relevancy"], r["context_precision"], r["context_recall"]) < THRESHOLD]
    if not flagged:
        print("  None — all rows met threshold.")
    else:
        for r in flagged:
            verdict = diagnose(r)
            print(
                f"  Q{r['idx']}: {verdict} "
                f"(faith={r['faithfulness']:.2f}, relev={r['answer_relevancy']:.2f}, "
                f"prec={r['context_precision']:.2f}, recall={r['context_recall']:.2f})"
            )

    print("\n=== RANKED WORST -> BEST (COMBINED EQUAL-WEIGHT MEAN) ===")
    for r in sorted(rows, key=lambda x: x["combined"]):
        print(f"  Q{r['idx']}  score={r['combined']:.2f}  {r['question'][:60]}")

    print(f"\nEvaluation wall-clock time: {elapsed:.2f} s")
    print(f"Total judge calls consumed: {judge_calls}")


if __name__ == "__main__":
    main()

# ---------------------------------------------------------------------------
# Written Answers:
# 1. Worst row & first change to make:
#    Inspect the lowest-ranked row above: if context_precision dropped because k=3
#    pulled extra unrelated passages from a 6-line corpus, lower k to 1 or 2 at the
#    retrieval stage (or tighten similarity thresholding). If Q6 (unanswerable) scored
#    low on recall, that reflects the corpus lacking the fact rather than a generator bug.
#
# 2. Why high faithfulness paired with low answer relevancy is NOT a contradiction:
#    A model can quote a completely true, context-supported sentence that answers the
#    WRONG question. It did not hallucinate (faithfulness = high), yet it failed to help
#    the user (answer relevancy = low).
