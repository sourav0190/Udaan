# Name: Sourav | Module 4 Assignment 2 - Task 3: Build the RAG pipeline & generate eval_dataset.json
# Generator: Ollama codellama:latest | Embedding model: Ollama all-minilm (local)
# Judge model: N/A (this script builds the index and runs the live RAG pipeline)

import json
import os

import requests
from langchain_community.document_loaders import TextLoader
from langchain_community.vectorstores import FAISS
from langchain_core.embeddings import Embeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

OLLAMA_EMBED_URL = "http://localhost:11434/api/embed"
OLLAMA_CHAT_URL = "http://localhost:11434/api/chat"
EMBED_MODEL = "all-minilm"
GEN_MODEL = "codellama:latest"

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CORPUS_PATH = os.path.join(BASE_DIR, "corpus.txt")
INDEX_DIR = os.path.join(BASE_DIR, "faiss_corpus_index")
EVAL_PATH = os.path.join(BASE_DIR, "eval_dataset.json")

# 6 questions: 4 direct, 1 multi-passage synthesis (Q5), 1 unanswerable from corpus (Q6)
EVAL_QUESTIONS = [
    (
        "What replaces recurrence in the Transformer architecture?",
        "Self-attention replaces recurrence entirely in the Transformer architecture.",
    ),
    (
        "How many stacked layers are in the encoder and decoder?",
        "Both the encoder and decoder are each built from six identical stacked layers.",
    ),
    (
        "Which optimizer and warmup schedule were used during training?",
        "Training used the Adam optimizer with a warmup of four thousand steps.",
    ),
    (
        "What regularisation techniques and values were combined?",
        "Residual dropout of 0.1 was combined with label smoothing of 0.1.",
    ),
    (
        "Compare the model dimension of multi-head attention with the inner size of the feed-forward network.",
        "Multi-head attention has a model dimension of 512 (8 parallel heads), while the position-wise feed-forward network has an inner size of 2048.",
    ),
    (
        "What GPU hardware and total training hours were used to train the Transformer?",
        "Not stated in the corpus.",
    ),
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


def get_or_build_store(embedder):
    """Load FAISS index from disk if present, otherwise chunk, embed, save, and return it."""
    if os.path.exists(os.path.join(INDEX_DIR, "index.faiss")):
        return FAISS.load_local(INDEX_DIR, embedder, allow_dangerous_deserialization=True)
    docs = TextLoader(CORPUS_PATH, encoding="utf-8").load()
    # Split line-by-line so each passage in corpus.txt is its own clean retrievable chunk
    splitter = RecursiveCharacterTextSplitter(separators=["\n"], chunk_size=180, chunk_overlap=0)
    chunks = [c for c in splitter.split_documents(docs) if c.page_content.strip()]
    store = FAISS.from_documents(chunks, embedder)
    store.save_local(INDEX_DIR)
    return store


def generate_answer(question, contexts):
    """Generate a grounded answer using only the retrieved passages."""
    context_block = "\n".join(f"- {c}" for c in contexts)
    resp = requests.post(
        OLLAMA_CHAT_URL,
        json={
            "model": GEN_MODEL,
            "messages": [
                {
                    "role": "system",
                    "content": (
                        "Answer the question using ONLY the provided context lines. "
                        "If the context does not contain the answer, reply exactly: "
                        "'Not stated in the corpus.' Keep answers concise."
                    ),
                },
                {
                    "role": "user",
                    "content": f"Context:\n{context_block}\n\nQuestion: {question}",
                },
            ],
            "stream": False,
            "options": {"temperature": 0.0, "num_predict": 120},
        },
        timeout=120,
    )
    resp.raise_for_status()
    return resp.json()["message"]["content"].strip()


def main():
    """Run all 6 questions through the RAG pipeline and save aligned eval_dataset.json."""
    embedder = OllamaLocalEmbeddings()
    store = get_or_build_store(embedder)
    retriever = store.as_retriever(search_kwargs={"k": 3})

    questions, answers, contexts_list, ground_truths = [], [], [], []
    print(f"Running {len(EVAL_QUESTIONS)} questions through RAG pipeline (k=3)...\n")

    for idx, (question, truth) in enumerate(EVAL_QUESTIONS, start=1):
        docs = retriever.invoke(question)
        ctx = [d.page_content.strip() for d in docs]
        ans = generate_answer(question, ctx)
        questions.append(question)
        answers.append(ans)
        contexts_list.append(ctx)
        ground_truths.append(truth)
        first_line = ans.splitlines()[0] if ans else ""
        print(f"Q{idx} [chunks={len(ctx)}] {question}")
        print(f"   -> {first_line}\n")

    # Verify alignment and non-empty contexts before writing eval_dataset.json
    assert len(questions) == len(answers) == len(contexts_list) == len(ground_truths), "Misaligned dataset!"
    assert all(len(c) > 0 for c in contexts_list), "Empty contexts entry detected!"

    payload = {
        "question": questions,
        "answer": answers,
        "contexts": contexts_list,
        "ground_truth": ground_truths,
    }
    with open(EVAL_PATH, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, ensure_ascii=False)
    print(f"Saved validated dataset ({len(questions)} rows) to {EVAL_PATH}")


if __name__ == "__main__":
    main()

# ---------------------------------------------------------------------------
# Written Answers:
# 1. What the system did with the unanswerable question (Q6) and why that matters:
#    The corpus never mentions GPU hardware or training hours, so the strict system
#    prompt instructed the model to abstain ("Not stated in the corpus.") instead of
#    recalling pretrained knowledge (e.g., 8 P100 GPUs). Abstaining is the exact
#    behaviour you want in a grounded RAG system to prevent silent hallucinations.
#
# 2. Which two saved fields could not be written by hand, and why that matters in Task 4:
#    `answer` and `contexts` must come from the live pipeline run because Task 4 grades
#    what YOUR retriever actually fetched and what YOUR generator actually replied.
#    Hand-writing them would evaluate your imagination instead of the real RAG system.
