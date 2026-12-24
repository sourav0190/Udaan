# Name: Prachi | Module 4 Assignment 1 - Task 5: Answer the question from retrieved chunks
# Main classes/functions: FAISS.load_local, as_retriever, OllamaLocalEmbeddings,
# requests.post (Ollama /api/chat), answer_question().

import os

import requests
from langchain_community.document_loaders import TextLoader
from langchain_community.vectorstores import FAISS
from langchain_core.embeddings import Embeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

OLLAMA_EMBED_URL = "http://localhost:11434/api/embed"
OLLAMA_CHAT_URL = "http://localhost:11434/api/chat"
EMBED_MODEL = "all-minilm"
CHAT_MODEL = "codellama:latest"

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
    """Reload the FAISS index from disk, or build it if missing so this script runs standalone."""
    if os.path.exists(os.path.join(INDEX_DIR, "index.faiss")):
        return FAISS.load_local(INDEX_DIR, embedder, allow_dangerous_deserialization=True)
    docs = TextLoader(DOC_PATH, encoding="utf-8").load()
    chunks = RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap=100).split_documents(docs)
    store = FAISS.from_documents(chunks, embedder)
    store.save_local(INDEX_DIR)
    return store


_EMBEDDER = OllamaLocalEmbeddings()
_RETRIEVER = get_store(_EMBEDDER).as_retriever(search_kwargs={"k": 3})


def answer_question(question):
    """Retrieve the top 3 document chunks and generate a grounded answer using only those chunks."""
    docs = _RETRIEVER.invoke(question)
    context = "\n\n---\n\n".join(doc.page_content for doc in docs)

    messages = [
        {
            "role": "system",
            "content": (
                "Answer the user's question using ONLY the provided context. "
                "If the answer is not in the context, say 'Not found in the document.' "
                "Be concise and accurate."
            ),
        },
        {
            "role": "user",
            "content": f"Context:\n{context}\n\nQuestion: {question}",
        },
    ]

    resp = requests.post(
        OLLAMA_CHAT_URL,
        json={
            "model": CHAT_MODEL,
            "messages": messages,
            "stream": False,
            "options": {"temperature": 0.0, "num_predict": 160},
        },
        timeout=120,
    )
    resp.raise_for_status()
    return resp.json()["message"]["content"].strip()


if __name__ == "__main__":
    test_question = "How long is the warranty on screen repairs and battery replacements, and what voids it?"
    print(f"Question: {test_question}\n")
    print("Grounded Answer:")
    print(answer_question(test_question))

# How to verify the answer came from the document rather than the model's own memory:
# Compare every specific fact/number in the answer (e.g., 90-day screen warranty, 180-day battery
# warranty) against the retrieved chunks, or ask about a unique/fictional detail only in the file.
