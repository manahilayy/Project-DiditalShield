
import os
import re

def load_documents(folder_path):
    documents = []

    for filename in os.listdir(folder_path):
        if filename.endswith(".txt"):
            file_path = os.path.join(folder_path, filename)

            with open(file_path, "r", encoding="utf-8") as file:
                text = file.read()

            text = re.sub(r"\s+", " ", text).strip()

            if text:
                documents.append({
                    "text": text,
                    "source": filename,
                    "url": None
                })

    return documents


def chunk_documents(documents):
    chunks = []

    chunk_size = 800
    overlap = 100

    for document in documents:
        text = document["text"]
        start = 0

        while start < len(text):
            end = start + chunk_size
            chunk_text = text[start:end].strip()

            if chunk_text:
                chunks.append({
                    "text": chunk_text,
                    "source": document["source"],
                    "url": document["url"]
                })

            start += chunk_size - overlap

    return chunks
