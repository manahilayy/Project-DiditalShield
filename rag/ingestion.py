
"""
DigitalShield - Knowledge Base Ingestion

Loads Markdown and text documents recursively and
splits them into overlapping chunks for RAG retrieval.
"""

from pathlib import Path
import re


SUPPORTED_EXTENSIONS = {".txt", ".md"}


def load_documents(folder_path):
    """
    Load all supported documents from a folder and its subfolders.

    Each document retains its relative source path.
    """

    documents = []
    folder = Path(folder_path)

    if not folder.exists():
        raise FileNotFoundError(
            f"Knowledge base folder not found: {folder}"
        )

    if not folder.is_dir():
        raise NotADirectoryError(
            f"Expected a directory: {folder}"
        )

    for file_path in sorted(folder.rglob("*")):

        if not file_path.is_file():
            continue

        if file_path.suffix.lower() not in SUPPORTED_EXTENSIONS:
            continue

        try:
            text = file_path.read_text(encoding="utf-8-sig")

        except (UnicodeDecodeError, OSError) as error:
            print(f"Could not read {file_path}: {error}")
            continue

        # Normalize line endings and remove excessive whitespace
        text = text.replace("\r\n", "\n").replace("\r", "\n")
        text = re.sub(r"[ \t]+", " ", text)
        text = re.sub(r"\n{3,}", "\n\n", text)
        text = text.strip()

        if text:
            documents.append({
                "text": text,
                "source": str(file_path.relative_to(folder)),
                "url": None
            })

    return documents


def chunk_documents(documents, chunk_size=800, overlap=100):
    """
    Split documents into overlapping text chunks.

    Args:
        documents: List of loaded document dictionaries.
        chunk_size: Maximum target chunk length in characters.
        overlap: Number of overlapping characters.

    Returns:
        List of dictionaries containing text and source metadata.
    """

    if chunk_size <= 0:
        raise ValueError("chunk_size must be greater than zero.")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError(
            "overlap must be non-negative and smaller than chunk_size."
        )

    chunks = []
    step = chunk_size - overlap

    for document in documents:

        text = document.get("text", "").strip()

        if not text:
            continue

        start = 0

        while start < len(text):

            end = min(start + chunk_size, len(text))

            # Prefer ending at a paragraph or sentence boundary
            if end < len(text):
                boundary = text.rfind("\n", start, end)

                if boundary == -1:
                    boundary = text.rfind(". ", start, end)

                if boundary > start + chunk_size // 2:
                    end = boundary + 1

            chunk_text = text[start:end].strip()

            if chunk_text:
                chunks.append({
                    "text": chunk_text,
                    "source": document.get("source", "unknown"),
                    "url": document.get("url")
                })

            if end >= len(text):
                break

            start += step

    return chunks
