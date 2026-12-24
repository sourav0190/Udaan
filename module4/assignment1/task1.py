# Name: Sourav | Module 4 Assignment 1 - Task 1: Load a document and cut it into chunks
# Main classes/functions: TextLoader (langchain_community.document_loaders),
# RecursiveCharacterTextSplitter (langchain_text_splitters).

import os

from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

DOC_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sample_doc.txt")

# 1. Load the plain text file with TextLoader
loader = TextLoader(DOC_PATH, encoding="utf-8")
documents = loader.load()

# 2. Print document count and metadata attached to the first document
print(f"Documents loaded : {len(documents)}")
print(f"First metadata   : {documents[0].metadata}")
print(f"Total characters : {len(documents[0].page_content)}")

# 3. Split text into overlapping ~800-character chunks using the recursive splitter
splitter = RecursiveCharacterTextSplitter(
    chunk_size=800,
    chunk_overlap=100,
)
chunks = splitter.split_documents(documents)

# 4. Print chunk count and the full text of the first chunk
print(f"Chunks produced  : {len(chunks)}")
print("\n--- FIRST CHUNK ---")
print(chunks[0].page_content)

# Overlap keeps a short tail of the previous chunk repeated at the start of the next chunk
# so sentences or facts that straddle a split boundary are not cut in half and lost to search.
