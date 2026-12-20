
"""
Text cleaning utilities for DigitalShield.
"""

import re
import unicodedata


def clean_text(text: str) -> str:
    """
    Clean extracted text while preserving meaningful content and paragraphs.

    - Normalizes Unicode characters.
    - Removes null bytes and unwanted control characters.
    - Standardizes line endings.
    - Removes excessive spaces and blank lines.
    - Preserves punctuation, URLs, and paragraph structure.

    Args:
        text: Raw text to clean.

    Returns:
        Cleaned text.
    """
    if not isinstance(text, str):
        raise TypeError("Input must be a string.")

    # Normalize Unicode characters
    text = unicodedata.normalize("NFKC", text)

    # Standardize line endings
    text = text.replace("\r\n", "\n").replace("\r", "\n")

    # Remove null bytes and unwanted control characters
    text = "".join(
        char for char in text
        if char == "\n" or char == "\t"
        or unicodedata.category(char)[0] != "C"
    )

    # Replace tabs and repeated horizontal whitespace
    text = text.replace("\t", " ")
    text = re.sub(r"[^\S\n]+", " ", text)

    # Remove spaces around line breaks
    text = re.sub(r" *\n *", "\n", text)

    # Limit excessive blank lines
    text = re.sub(r"\n{3,}", "\n\n", text)

    return text.strip()


def normalize_text(text: str) -> str:
    """Provide a convenient normalization function."""
    return clean_text(text)

