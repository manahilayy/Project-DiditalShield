import faiss
import numpy as np

from rag.embeddings import create_embeddings


def create_index(embeddings):
    dimension = embeddings.shape[1]

    index = faiss.IndexFlatL2(dimension)
    index.add(np.array(embeddings, dtype="float32"))

    return index


def search_index(index, query, chunks, k=3):
    query_embedding = create_embeddings(
        [{"text": query}]
    )

    distances, indices = index.search(
        query_embedding, min(k, index.ntotal)
    )

    results = []

    for i in indices[0]:
        if i != -1:
            results.append(chunks[i])

    return results