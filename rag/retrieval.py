
"""
DigitalShield - Semantic Retrieval

Creates a FAISS index and retrieves the most
relevant knowledge-base chunks for a user query.
"""

import faiss
import numpy as np

from rag.embeddings import create_embeddings


def create_index(embeddings):
    """Create a FAISS index from embedding vectors."""

    embeddings = np.asarray(embeddings, dtype="float32")

    if embeddings.ndim != 2:
        raise ValueError("Embeddings must be a 2D array.")

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatIP(dimension)

    if embeddings.shape[0] > 0:
        index.add(embeddings)

    return index


def search_index(index, query, chunks, k=3):
    """
    Retrieve the top-k most relevant chunks.

    Returns the original chunk objects, preserving
    their source metadata when available.
    """

    if not query or not query.strip():
        return []

    if k <= 0 or index.ntotal == 0:
        return []

    query_embedding = create_embeddings([query])

    if query_embedding.shape[1] != index.d:
        raise ValueError(
            "Query embedding dimension does not match FAISS index."
        )

    number_of_results = min(k, index.ntotal)

    scores, indices = index.search(
        query_embedding,
        number_of_results
    )

    results = []

    for position, chunk_index in enumerate(indices[0]):
        if chunk_index == -1:
            continue

        results.append(chunks[chunk_index])

    return results
