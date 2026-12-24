# Name: Sourav | Module 4 Assignment 1 - Task 3: Compare three ways to measure closeness
# Main classes/functions: numpy.array, numpy.dot, numpy.linalg.norm,
# cosine_similarity, dot_product, euclidean_distance.

import numpy as np

q = [0.90, 0.10, 0.00]
A = [0.80, 0.20, 0.10]
B = [0.00, 0.10, 0.90]


def cosine_similarity(v1, v2):
    """Return the cosine of the angle between two vectors (range -1 to 1)."""
    a, b = np.array(v1, dtype=float), np.array(v2, dtype=float)
    return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)))


def dot_product(v1, v2):
    """Return the dot product (sum of element-wise products) of two vectors."""
    return float(np.dot(np.array(v1, dtype=float), np.array(v2, dtype=float)))


def euclidean_distance(v1, v2):
    """Return the straight-line (L2) distance between two vectors."""
    return float(np.linalg.norm(np.array(v1, dtype=float) - np.array(v2, dtype=float)))


cos_a, cos_b = cosine_similarity(q, A), cosine_similarity(q, B)
dot_a, dot_b = dot_product(q, A), dot_product(q, B)
euc_a, euc_b = euclidean_distance(q, A), euclidean_distance(q, B)

print("Query q :", q)
print("Chunk A :", A)
print("Chunk B :", B)
print("-" * 52)
print(f"Cosine similarity   -> q vs A: {cos_a:.4f} | q vs B: {cos_b:.4f}")
print(f"Dot product         -> q vs A: {dot_a:.4f} | q vs B: {dot_b:.4f}")
print(f"Euclidean distance  -> q vs A: {euc_a:.4f} | q vs B: {euc_b:.4f}")
print("-" * 52)

winner = "A" if cos_a > cos_b else "B"
print(f"Better match under cosine similarity: Chunk {winner}")

# Cosine similarity is the usual default for text search because it compares direction (meaning)
# rather than raw vector length, making short and long passages fairly comparable.
