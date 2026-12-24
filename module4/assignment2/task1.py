# Name: Sourav | Module 4 Assignment 2 - Task 1: Show where word-overlap scoring breaks
# Generator: N/A (evaluation comparison only) | Embedding model: Ollama all-minilm (local)
# Judge model: N/A (deterministic overlap + cosine similarity over all-minilm vectors)

import math
import re
from collections import Counter

import numpy as np
import requests

OLLAMA_EMBED_URL = "http://localhost:11434/api/embed"
EMBED_MODEL = "all-minilm"

reference = "The model was trained using the Adam optimizer with a warmup schedule."
A = "The model was trained using the Adam optimizer with a warmup schedule."
B = "Training relied on Adam, ramping the learning rate up before decaying it."
C = "The model was trained using the Adam optimizer without any warmup at all."
D = "Adam."

CANDIDATES = [("A", A), ("B", B), ("C", C), ("D", D)]


def tokenize(text):
    """Lowercase and split text into alphanumeric word tokens."""
    return re.findall(r"[a-z0-9]+", text.lower())


def bleu_precision(cand, ref, max_n=2):
    """Compute BLEU-style clipped n-gram precision (1- and 2-grams) with brevity penalty."""
    c_toks = tokenize(cand)
    r_toks = tokenize(ref)
    if not c_toks:
        return 0.0

    precisions = []
    for n in range(1, max_n + 1):
        c_ngrams = Counter(tuple(c_toks[i : i + n]) for i in range(len(c_toks) - n + 1))
        r_ngrams = Counter(tuple(r_toks[i : i + n]) for i in range(len(r_toks) - n + 1))
        total = sum(c_ngrams.values())
        if total == 0:
            precisions.append(0.0)
            continue
        clipped = sum(min(count, r_ngrams[ng]) for ng, count in c_ngrams.items())
        precisions.append(clipped / total)

    if any(p == 0 for p in precisions):
        return 0.0
    geo_mean = math.exp(sum(math.log(p) for p in precisions) / len(precisions))
    bp = 1.0 if len(c_toks) > len(r_toks) else math.exp(1 - len(r_toks) / len(c_toks))
    return bp * geo_mean


def rouge_l_recall(cand, ref):
    """Compute ROUGE-L recall based on longest common subsequence (LCS) over words."""
    c_toks = tokenize(cand)
    r_toks = tokenize(ref)
    if not r_toks:
        return 0.0
    m, n = len(c_toks), len(r_toks)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if c_toks[i - 1] == r_toks[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    return dp[m][n] / n


def embed_texts(texts):
    """Fetch dense semantic embeddings from local Ollama all-minilm."""
    resp = requests.post(
        OLLAMA_EMBED_URL,
        json={"model": EMBED_MODEL, "input": texts},
        timeout=120,
    )
    resp.raise_for_status()
    return [np.array(vec, dtype=float) for vec in resp.json()["embeddings"]]


def cosine(v1, v2):
    """Compute cosine similarity between two numpy vectors."""
    return float(np.dot(v1, v2) / (np.linalg.norm(v1) * np.linalg.norm(v2)))


def main():
    """Score candidates A-D on overlap & semantic similarity, compare rankings, trigger assertion."""
    vectors = embed_texts([reference] + [text for _, text in CANDIDATES])
    ref_vec = vectors[0]
    cand_vecs = vectors[1:]

    rows = []
    for (label, text), vec in zip(CANDIDATES, cand_vecs):
        rows.append({
            "label": label,
            "bleu": bleu_precision(text, reference),
            "rouge_l": rouge_l_recall(text, reference),
            "cosine": cosine(vec, ref_vec),
        })

    print(f"Reference: {reference}\n")
    print(f"{'CANDIDATE':<11}{'BLEU_PREC':>11}{'ROUGE_L_REC':>13}{'COSINE_SIM':>12}")
    print("-" * 47)
    for r in rows:
        print(f"{r['label']:<11}{r['bleu']:>11.4f}{r['rouge_l']:>13.4f}{r['cosine']:>12.4f}")

    rank_bleu = [r["label"] for r in sorted(rows, key=lambda x: x["bleu"], reverse=True)]
    rank_rouge = [r["label"] for r in sorted(rows, key=lambda x: x["rouge_l"], reverse=True)]
    rank_cos = [r["label"] for r in sorted(rows, key=lambda x: x["cosine"], reverse=True)]

    print("\n=== RANKINGS (BEST -> WORST) ===")
    print(f"BLEU precision   : {' > '.join(rank_bleu)}")
    print(f"ROUGE-L recall   : {' > '.join(rank_rouge)}")
    print(f"Cosine similarity: {' > '.join(rank_cos)}")

    print("\n=== RANKING DISAGREEMENTS ===")
    disagreements = []
    if rank_bleu != rank_cos:
        disagreements.append(f"BLEU ({rank_bleu}) vs Cosine ({rank_cos})")
    if rank_rouge != rank_cos:
        disagreements.append(f"ROUGE-L ({rank_rouge}) vs Cosine ({rank_cos})")
    if rank_bleu != rank_rouge:
        disagreements.append(f"BLEU ({rank_bleu}) vs ROUGE-L ({rank_rouge})")
    if not disagreements:
        print("  - None (all three ranked A > C > B > D; even dense embeddings were fooled by single-word negation 'without').")
    else:
        for d in disagreements:
            print(f"  - {d}")

    # Triggered assertion: correct paraphrase B MUST outrank factually wrong C — overlap fails this!
    by_lbl = {r["label"]: r for r in rows}
    print("\n=== ASSERTION CHECK (PARAPHRASE B MUST BEAT WRONG C ON OVERLAP) ===")
    try:
        assert by_lbl["B"]["bleu"] > by_lbl["C"]["bleu"] and by_lbl["B"]["rouge_l"] > by_lbl["C"]["rouge_l"], (
            f"OVERLAP FAILURE: Wrong candidate C (BLEU={by_lbl['C']['bleu']:.4f}, "
            f"ROUGE-L={by_lbl['C']['rouge_l']:.4f}) outranked correct paraphrase B "
            f"(BLEU={by_lbl['B']['bleu']:.4f}, ROUGE-L={by_lbl['B']['rouge_l']:.4f})!"
        )
    except AssertionError as err:
        print(f"ASSERTION TRIGGERED: {err}")

    print("Script continued past the triggered assertion cleanly.")


if __name__ == "__main__":
    main()

# ---------------------------------------------------------------------------
# Written Answers:
# 1. Which candidate each scoring method preferred, and what it measures:
#    Excluding exact copy A, BLEU and ROUGE-L both strongly preferred C (the factually
#    wrong negation) over B (the correct paraphrase) because C shares almost the exact
#    surface wording of the reference. Cosine similarity measures directional meaning
#    in embedding space, though subtle single-word negations like "without" can still
#    keep embeddings close—showing why an LLM judge is needed alongside embeddings.
#
# 2. Why neither overlap score can detect an invented fact:
#    Overlap metrics only count matching words and sequences against a reference string;
#    they do not understand truth, negation, or entailment, and they never inspect the
#    retrieved source chunks. A hallucinated or contradicted claim wrapped in familiar
#    reference phrasing still earns a high overlap score.
