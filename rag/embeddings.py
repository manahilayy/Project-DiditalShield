
"""
DigitalShield - Semantic Embeddings

Converts knowledge-base text into numerical vectors
using the Sentence Transformers model.
"""

import numpy as np
from sentence_transformers import SentenceTransformer


# Load the model once and reuse it
_model = None


def get_model():
    global _model

    if _model is None:
        _model = SentenceTransformer("all-MiniLM-L6-v2")

    return _model


def create_embeddings(chunks):
    """
    Generate semantic embeddings for text chunks.

    Accepts a list of dictionaries containing 'text'
    or a list of plain text strings.

    Returns a NumPy array of float32 vectors.
    """

    if not chunks:
        return np.empty((0, 384), dtype="float32")

    texts = [
        item["text"] if isinstance(item, dict) else item
        for item in chunks
    ]

    model = get_model()

    embeddings = model.encode(
        texts,
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    return np.asarray(embeddings, dtype="float32")
