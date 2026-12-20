import numpy as np
from rag.retrieval import create_index, search_index


def test_create_index():
    embeddings = np.array([
        [1.0, 0.0],
        [0.0, 1.0],
        [1.0, 1.0]
    ], dtype="float32")

    index = create_index(embeddings)

    assert index.ntotal == 3
    assert index.d == 2


def test_search_index():
    embeddings = np.array([
        [1.0, 0.0],
        [0.0, 1.0],
        [1.0, 1.0]
    ], dtype="float32")

    chunks = [
        "First document",
        "Second document",
        "Third document"
    ]

    index = create_index(embeddings)

    results = search_index(
        index,
        "test query",
        chunks,
        k=2
    )

    assert len(results) == 2
    assert all(result in chunks for result in results)


def test_search_empty_index():
    embeddings = np.empty((0, 2), dtype="float32")
    index = create_index(embeddings)

    results = search_index(
        index,
        "test query",
        [],
        k=3
    )

    assert results == []
