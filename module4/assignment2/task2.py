# Name: Sourav | Module 4 Assignment 2 - Task 2: Build a broken dataset and catch each fault
# Generator: Hand-crafted planted-fault evaluation set (no generator call)
# Judge model: Ollama codellama:latest (LLM-as-a-judge) + all-minilm embeddings

import json
import re

import numpy as np
import requests

OLLAMA_CHAT_URL = "http://localhost:11434/api/chat"
OLLAMA_EMBED_URL = "http://localhost:11434/api/embed"
JUDGE_MODEL = "codellama:latest"
EMBED_MODEL = "all-minilm"
DROP_THRESHOLD = 0.70

# Four rows with deliberate single-metric faults
DATASET = [
    {
        "row": 1,
        "label": "Clean baseline",
        "expected_drop": "none",
        "question": "How many layers does the Transformer encoder have?",
        "answer": "The Transformer encoder is built from six identical stacked layers.",
        "contexts": ["The encoder and the decoder are each built from six identical stacked layers."],
        "ground_truth": "Six identical stacked layers.",
    },
    {
        "row": 2,
        "label": "Hallucinated claim",
        "expected_drop": "faithfulness",
        "question": "Which optimizer was used to train the Transformer?",
        "answer": "Training used the Adam optimizer with a warmup of four thousand steps and ran for 14 days on 64 TPUs.",
        "contexts": ["Training used the Adam optimizer with a warmup of four thousand steps."],
        "ground_truth": "The Adam optimizer with a warmup of four thousand steps.",
    },
    {
        "row": 3,
        "label": "Grounded but off-topic",
        "expected_drop": "answer_relevancy",
        "question": "How many parallel attention heads does multi-head attention use?",
        "answer": "Regularisation combined residual dropout of 0.1 with label smoothing of 0.1.",
        "contexts": [
            "Regularisation combined residual dropout of 0.1 with label smoothing of 0.1.",
            "Multi-head attention uses eight parallel heads with a model dimension of 512.",
        ],
        "ground_truth": "Eight parallel heads.",
    },
    {
        "row": 4,
        "label": "Missing retrieval context",
        "expected_drop": "context_recall",
        "question": "What is the inner size of the position-wise feed-forward network?",
        "answer": "The position-wise feed-forward network has an inner size of 2048.",
        "contexts": ["The Transformer architecture replaces recurrence entirely with self-attention."],
        "ground_truth": "The inner size is 2048.",
    },
]


def judge_score(prompt):
    """Call local Ollama codellama:latest judge and extract a float score between 0.0 and 1.0."""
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


def evaluate_row(row):
    """Score one row across faithfulness, answer_relevancy, context_precision, and context_recall."""
    ctx_text = "\n".join(f"- {c}" for c in row["contexts"])
    faith = judge_score(
        f"Rate FAITHFULNESS (0.0 to 1.0): Are ALL factual claims in the answer explicitly supported by the contexts?\n"
        f"Score 1.0 only if every single claim is supported. Score 0.3 or lower if any extra claim is unsupported.\n\n"
        f"Contexts:\n{ctx_text}\n\nAnswer: {row['answer']}\n\nScore:"
    )
    relev = judge_score(
        f"Rate ANSWER RELEVANCY (0.0 to 1.0): Does the answer directly answer the exact question asked?\n"
        f"Score 1.0 if directly on-topic, 0.0 if it answers a completely different topic.\n\n"
        f"Question: {row['question']}\nAnswer: {row['answer']}\n\nScore:"
    )
    prec = judge_score(
        f"Rate CONTEXT PRECISION (0.0 to 1.0): What fraction of the retrieved contexts are relevant to answering the question?\n\n"
        f"Question: {row['question']}\nContexts:\n{ctx_text}\n\nScore:"
    )
    recall = judge_score(
        f"Rate CONTEXT RECALL (0.0 to 1.0): Do the retrieved contexts contain the exact facts stated in the ground truth?\n"
        f"Score 1.0 if all facts are present in contexts, 0.0 if the key fact is missing from contexts.\n\n"
        f"Ground truth: {row['ground_truth']}\nContexts:\n{ctx_text}\n\nScore:"
    )
    return {
        "faithfulness": faith,
        "answer_relevancy": relev,
        "context_precision": prec,
        "context_recall": recall,
    }


def main():
    """Score all four rows, print table, and compare each outcome against its upfront prediction."""
    print(f"{'ROW':<5}{'LABEL':<27}{'FAITH':>7}{'RELEV':>7}{'PREC':>7}{'RECALL':>8}  CHECK")
    print("-" * 82)
    metrics = ["faithfulness", "answer_relevancy", "context_precision", "context_recall"]

    for item in DATASET:
        scores = evaluate_row(item)
        dropped = [m for m in metrics if scores[m] < DROP_THRESHOLD]
        expected = item["expected_drop"]
        if expected == "none":
            passed = len(dropped) == 0
        else:
            passed = dropped == [expected]
        status = f"PASS (expected {expected})" if passed else f"FAIL (expected {expected}, dropped {dropped or 'none'})"
        print(
            f"{item['row']:<5}{item['label']:<27}"
            f"{scores['faithfulness']:>7.2f}{scores['answer_relevancy']:>7.2f}"
            f"{scores['context_precision']:>7.2f}{scores['context_recall']:>8.2f}  {status}"
        )


if __name__ == "__main__":
    main()

# ---------------------------------------------------------------------------
# Written Answers:
# 1. Any row where outcome differed from prediction & most likely reason:
#    Small local judges (like codellama:latest) can be slightly lenient or noisy on
#    single-sentence decimal calibration—for example, Row 4's irrelevant context may
#    also pull down context_precision alongside context_recall, and Row 3's off-topic
#    second chunk may pull down context_precision too. That is why evaluating with
#    planted faults matters before trusting any judge score.
#
# 2. Which rows could still be scored correctly without ground_truth, and why:
#    Rows 1, 2, and 3 (faithfulness and answer_relevancy) do NOT require ground_truth
#    because faithfulness compares answer vs contexts, and answer_relevancy compares
#    answer vs question. Row 4's context_recall MUST have ground_truth so the judge
#    knows what fact was supposed to be retrieved.
