# Name: Prachi | Module 4 Assignment 1 - Task 4: Search the store for a question
# Main classes/functions: FAISS.load_local, similarity_search_with_score,
# OllamaLocalEmbeddings (reused from Task 2 logic; auto-rebuilds index if missing).

import os

import requests
from langchain_community.document_loaders import TextLoader
from langchain_community.vectorstores import FAISS
from langchain_core.embeddings import Embeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

OLLAMA_EMBED_URL = "http://localhost:11434/api/embed"
EMBED_MODEL = "all-minilm"

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DOC_PATH = os.path.join(BASE_DIR, "sample_doc.txt")
INDEX_DIR = os.path.join(BASE_DIR, "faiss_index")


class OllamaLocalEmbeddings(Embeddings):
    """Lightweight LangChain Embeddings wrapper calling Ollama's local /api/embed endpoint."""

    def __init__(self, model=EMBED_MODEL, url=OLLAMA_EMBED_URL):
        self.model = model
        self.url = url

    def _embed_batch(self, texts):
        resp = requests.post(
            self.url,
            json={"model": self.model, "input": texts},
            timeout=120,
        )
        resp.raise_for_status()
        return resp.json()["embeddings"]

    def embed_documents(self, texts):
        return self._embed_batch(texts)

    def embed_query(self, text):
        return self._embed_batch([text])[0]


def get_store(embedder):
    """Reload the FAISS index from disk, or build and save it if missing so this file runs standalone."""
    if os.path.exists(os.path.join(INDEX_DIR, "index.faiss")):
        return FAISS.load_local(INDEX_DIR, embedder, allow_dangerous_deserialization=True)
    docs = TextLoader(DOC_PATH, encoding="utf-8").load()
    chunks = RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap=100).split_documents(docs)
    store = FAISS.from_documents(chunks, embedder)
    store.save_local(INDEX_DIR)
    return store


if __name__ == "__main__":
    embedder = OllamaLocalEmbeddings()
    store = get_store(embedder)

    question = "How long is the warranty on screen repairs and what voids it?"
    results = store.similarity_search_with_score(question, k=3)

    print(f"Question: {question}")
    print("Top 3 matches (lower L2 distance score = closer match):")
    print("=" * 72)
    for rank, (doc, score) in enumerate(results, start=1):
        preview = " / ".join(doc.page_content.splitlines()[:2])
        print(f"{rank}. score={score:.4f} | {preview}")

# k controls how many top chunks are retrieved; setting k too high pulls in irrelevant noise,
# wastes prompt tokens, and can confuse or distract the model when answering.
