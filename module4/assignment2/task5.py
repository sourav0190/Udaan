# Name: Prachi | Module 4 Assignment 2 - Task 5: Change one setting (k) and prove whether it helped
# Generator: Ollama codellama:latest | Embedding model: Ollama all-minilm (local)
# Judge model: Ollama codellama:latest (LLM-as-a-judge)

import csv
import os
import re
import time

import requests
from langchain_community.document_loaders import TextLoader
from langchain_community.vectorstores import FAISS
from langchain_core.embeddings import Embeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

OLLAMA_EMBED_URL = "http://localhost:11434/api/embed"
OLLAMA_CHAT_URL = "http://localhost:11434/api/chat"
EMBED_MODEL = "all-minilm"
MODEL = "codellama:latest"

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CORPUS_PATH = os.path.join(BASE_DIR, "corpus.txt")
INDEX_DIR = os.path.join(BASE_DIR, "faiss_corpus_index")
SWEEP_CSV = os.path.join(BASE_DIR, "sweep_results.csv")

K_VALUES = [1, 3, 5]

EVAL_QUESTIONS = [
    ("What replaces recurrence in the Transformer architecture?", "Self-attention replaces recurrence entirely in the Transformer architecture."),
    ("How many stacked layers are in the encoder and decoder?", "Both the encoder and decoder are each built from six identical stacked layers."),
    ("Which optimizer and warmup schedule were used during training?", "Training used the Adam optimizer with a warmup of four thousand steps."),
    ("What regularisation techniques and values were combined?", "Residual dropout of 0.1 was combined with label smoothing of 0.1."),
    ("Compare the model dimension of multi-head attention with the inner size of the feed-forward network.", "Multi-head attention has a model dimension of 512 (8 parallel heads), while the position-wise feed-forward network has an inner size of 2048."),
    ("What GPU hardware and total training hours were used to train the Transformer?", "Not stated in the corpus."),
]


class OllamaLocalEmbeddings(Embeddings):
    """LangChain Embeddings wrapper backed by local Ollama /api/embed."""

    def __init__(self, model=EMBED_MODEL, url=OLLAMA_EMBED_URL):
        self.model = model
        self.url = url

    def _embed(self, texts):
        resp = requests.post(self.url, json={"model": self.model, "input": texts}, timeout=120)
        resp.raise_for_status()
        return resp.json()["embeddings"]

    def embed_documents(self, texts):
        return self._embed(texts)

    def embed_query(self, text):
        return self._embed([text])[0]


def get_store(embedder):
    """Load the saved FAISS index from disk or build it from corpus.txt if absent."""
    if os.path.exists(os.path.join(INDEX_DIR, "index.faiss")):
        return FAISS.load_local(INDEX_DIR, embedder, allow_dangerous_deserialization=True)
    docs = TextLoader(CORPUS_PATH, encoding="utf-8").load()
    chunks = [
        c for c in RecursiveCharacterTextSplitter(separators=["\n"], chunk_size=180, chunk_overlap=0).split_documents(docs)
        if c.page_content.strip()
    ]
    store = FAISS.from_documents(chunks, embedder)
    store.save_local(INDEX_DIR)
    return store


def chat_call(system_prompt, user_prompt, num_predict=100):
    """Execute one deterministic Ollama chat completion."""
    resp = requests.post(
        OLLAMA_CHAT_URL,
        json={
            "model": MODEL,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            "stream": False,
            "options": {"temperature": 0.0, "num_predict": num_predict},
        },
        timeout=120,
    )
    resp.raise_for_status()
    return resp.json()["message"]["content"].strip()


def judge_score(prompt):
    """Ask the local judge for a single decimal score between 0.0 and 1.0."""
    raw = chat_call(
        "You are a strict RAG evaluator. Reply with ONLY a single decimal number between 0.0 and 1.0.",
        prompt,
        num_predict=12,
    )
    match = re.search(r"(?:1\.0+|0?\.\d+|1|0)", raw)
    return max(0.0, min(1.0, float(match.group(0)))) if match else 0.0


def main():
    """Sweep k across [1, 3, 5] holding everything else fixed, log CSV, and pick the winner."""
    store = get_store(OllamaLocalEmbeddings())
    summary = []
    all_rows = []

    for k in K_VALUES:
        retriever = store.as_retriever(search_kwargs={"k": k})
        t0 = time.perf_counter()
        k_rows = []
        total_ctx_chars = 0

        for idx, (question, truth) in enumerate(EVAL_QUESTIONS, start=1):
            docs = retriever.invoke(question)
            contexts = [d.page_content.strip() for d in docs]
            ctx_text = "\n".join(f"- {c}" for c in contexts)
            total_ctx_chars += sum(len(c) for c in contexts)

            answer = chat_call(
                "Answer using ONLY the provided context lines. If not present, say 'Not stated in the corpus.' Be concise.",
                f"Context:\n{ctx_text}\n\nQuestion: {question}",
                num_predict=100,
            )

            faith = judge_score(f"Rate FAITHFULNESS (0.0-1.0): Are ALL claims in answer supported by contexts?\nContexts:\n{ctx_text}\nAnswer: {answer}\nScore:")
            relev = judge_score(f"Rate ANSWER RELEVANCY (0.0-1.0): Does answer address question (or abstain if absent)?\nQuestion: {question}\nAnswer: {answer}\nScore:")
            prec = judge_score(f"Rate CONTEXT PRECISION (0.0-1.0): Fraction of contexts useful for the question?\nQuestion: {question}\nContexts:\n{ctx_text}\nScore:")
            rec = judge_score(f"Rate CONTEXT RECALL (0.0-1.0): Do contexts contain facts needed for ground truth?\nGround truth: {truth}\nContexts:\n{ctx_text}\nScore:")

            row = {
                "k": k,
                "q_idx": idx,
                "question": question,
                "ctx_chars": sum(len(c) for c in contexts),
                "faithfulness": faith,
                "answer_relevancy": relev,
                "context_precision": prec,
                "context_recall": rec,
            }
            k_rows.append(row)
            all_rows.append(row)

        elapsed = time.perf_counter() - t0
        n = len(k_rows)
        summary.append({
            "k": k,
            "faith": sum(r["faithfulness"] for r in k_rows) / n,
            "relev": sum(r["answer_relevancy"] for r in k_rows) / n,
            "prec": sum(r["context_precision"] for r in k_rows) / n,
            "rec": sum(r["context_recall"] for r in k_rows) / n,
            "avg_chars": total_ctx_chars / n,
            "elapsed": elapsed,
        })

    # Write per-row sweep results to sweep_results.csv
    with open(SWEEP_CSV, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=["k", "q_idx", "question", "ctx_chars", "faithfulness", "answer_relevancy", "context_precision", "context_recall"],
        )
        writer.writeheader()
        writer.writerows(all_rows)

    print("=== CONTROLLED RETRIEVAL SWEEP (VARYING k) ===")
    print(f"{'k':<4}{'FAITH':>7}{'RELEV':>7}{'PREC':>7}{'RECALL':>8}{'AVG_CHARS':>11}{'TIME(s)':>9}{'MEAN':>7}")
    print("-" * 60)
    for s in summary:
        mean_all = (s["faith"] + s["relev"] + s["prec"] + s["rec"]) / 4.0
        s["mean"] = mean_all
        print(f"{s['k']:<4}{s['faith']:>7.2f}{s['relev']:>7.2f}{s['prec']:>7.2f}{s['rec']:>8.2f}{s['avg_chars']:>11.1f}{s['elapsed']:>9.1f}{mean_all:>7.2f}")

    # Winner rule: highest equal-weight mean of all 4 metrics; tie-break by smaller avg_chars (lower cost).
    baseline = summary[0]
    winner = max(summary, key=lambda s: (round(s["mean"], 4), -s["avg_chars"]))
    print(f"\nWinner: k={winner['k']} (mean={winner['mean']:.2f}, vs baseline k={baseline['k']} mean={baseline['mean']:.2f})")
    print("Deltas vs baseline:")
    for key, label in (("faith", "faithfulness"), ("relev", "answer_relevancy"), ("prec", "context_precision"), ("rec", "context_recall")):
        delta = winner[key] - baseline[key]
        print(f"  {label:<18}: {delta:+.2f}")
        if delta < 0:
            print(f"  WARNING: {label} MOVED DOWN ({delta:+.2f}) while optimizing overall mean!")

    print(f"\nSaved per-row sweep data ({len(all_rows)} rows) to {SWEEP_CSV}")


if __name__ == "__main__":
    main()

# ---------------------------------------------------------------------------
# Written Answers:
# 1. Which metrics moved and which stayed flat, and why:
#    As k increased from 1 to 3 to 5, context_recall typically rose on the
#    multi-passage question (Q5 needs BOTH attention dimension AND FFN size),
#    while context_precision fell because extra unrelated passages were injected
#    on single-fact questions. Faithfulness tends to stay high when the generator
#    strictly follows context.
#
# 2. Was the winning k worth its extra context cost per question?
#    Compare AVG_CHARS above: moving from k=1 (~70 chars) to k=3 (~215 chars)
#    roughly triples prompt context per call, whereas k=5 (~360 chars) sends almost
#    the entire 6-line corpus every time. Choose the smallest k that captures the
#    multi-passage question without paying unnecessary context cost on irrelevant noise.
