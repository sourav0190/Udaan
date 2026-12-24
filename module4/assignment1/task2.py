# Name: Sourav | Module 4 Assignment 1 - Task 2: Turn chunks into vectors and store them
# Main classes/functions: TextLoader, RecursiveCharacterTextSplitter, Embeddings (custom Ollama
# wrapper calling local /api/embed), FAISS.from_documents, save_local, FAISS.load_local.

import os

import requests
from langchain_community.document_loaders import TextLoader
from langchain_community.vectorstores import FAISS
from langchain_core.embeddings import Embeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

# Embedding model: all-minilm served locally via Ollama (no API key, no per-use cost).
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


def load_and_split():
    """Load sample_doc.txt and split it into ~800-character overlapping chunks."""
    documents = TextLoader(DOC_PATH, encoding="utf-8").load()
    splitter = RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap=100)
    return splitter.split_documents(documents)


def build_and_save_index(embeddings):
    """Embed all chunks, build a FAISS vector store, and save it to disk."""
    chunks = load_and_split()
    store = FAISS.from_documents(chunks, embeddings)
    store.save_local(INDEX_DIR)
    return store, len(chunks)


if __name__ == "__main__":
    embedder = OllamaLocalEmbeddings()
    store, chunk_count = build_and_save_index(embedder)
    print(f"Embedded {chunk_count} chunks with local Ollama model '{EMBED_MODEL}'.")
    print(f"Saved FAISS vector store to: {INDEX_DIR}")

    # Reload from disk without recomputing chunk embeddings
    reloaded = FAISS.load_local(INDEX_DIR, embedder, allow_dangerous_deserialization=True)
    print(f"Reload confirmed! Stored vectors: {reloaded.index.ntotal} | Vector dimension: {reloaded.index.d}")
