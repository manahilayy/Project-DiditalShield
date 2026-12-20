import numpy as np
import hashlib


def create_embeddings(chunks):
    embeddings = []

    for chunk in chunks:
        text = chunk["text"].lower()
        vector = np.zeros(384, dtype="float32")

        words = text.split()

        for word in words:
            index = int(
                hashlib.md5(word.encode()).hexdigest(),
                16
            ) % 384

            vector[index] += 1

        norm = np.linalg.norm(vector)

        if norm > 0:
            vector = vector / norm

        embeddings.append(vector)

    return np.array(embeddings, dtype="float32")