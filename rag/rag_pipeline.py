
from pathlib import Path

from rag.ingestion import load_documents, chunk_documents
from rag.embeddings import create_embeddings
from rag.retrieval import create_index, search_index
from rag.generator import generate_answer

from backend import (
    online_harassment,
    online_scams,
    identity_theft,
    privacy_violations,
    reporting_channels,
)


# ==================================================
# PROJECT PATHS
# ==================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent
KNOWLEDGE_BASE_PATH = PROJECT_ROOT / "knowledge_base"


# ==================================================
# LOAD KNOWLEDGE BASE
# ==================================================

def load_all_documents():

    documents = []

    # Load Markdown and text knowledge-base documents
    try:
        file_documents = load_documents(str(KNOWLEDGE_BASE_PATH))

        if file_documents:
            documents.extend(file_documents)

    except Exception as error:
        print(f"Knowledge-base loading error: {error}")

    # Load existing backend-authored resources
    backend_modules = [
        online_harassment,
        online_scams,
        identity_theft,
        privacy_violations,
        reporting_channels,
    ]

    for module in backend_modules:

        try:
            document = module.get_document()

            content = document.get("content", "")

            if content and content.strip():

                documents.append({
                    "text": content,
                    "source": document.get(
                        "file_name",
                        document.get("title", module.__name__)
                    ),
                })

        except Exception as error:
            print(
                f"Could not load {module.__name__}: {error}"
            )

    return documents


# ==================================================
# CREATE RAG INDEX
# ==================================================

print("Loading DigitalShield knowledge base...")

documents = load_all_documents()

print(f"Documents loaded: {len(documents)}")

chunks = chunk_documents(documents)

print(f"Chunks created: {len(chunks)}")

if not chunks:

    index = None

else:

    embeddings = create_embeddings(chunks)

    index = create_index(embeddings)

    print("DigitalShield retrieval index created successfully.")


# ==================================================
# PREPARE RETRIEVED CONTEXT
# ==================================================

def prepare_context(results):

    context_parts = []

    for result in results:

        if isinstance(result, dict):

            text = result.get("text", "")

            source = result.get(
                "source",
                "DigitalShield Knowledge Base"
            )

        else:

            text = str(result)

            source = "DigitalShield Knowledge Base"

        if text and text.strip():

            context_parts.append(
                f"SOURCE: {source}\n"
                f"INFORMATION:\n{text}"
            )

    return "\n\n".join(context_parts)


# ==================================================
# ASK QUESTION
# ==================================================

def ask_question(question):

    if not question or not question.strip():

        return "Please enter a question."

    if index is None or not chunks:

        return (
            "The DigitalShield knowledge base is currently "
            "unavailable. Please try again later."
        )

    try:

        # Retrieve relevant information for this question
        results = search_index(
            index,
            question,
            chunks,
            k=4
        )

        if not results:

            context = (
                "No directly relevant information was retrieved. "
                "Do not invent information. Explain limitations "
                "and ask a useful follow-up question if necessary."
            )

        else:

            context = prepare_context(results)

        # Generate a fresh answer for the current question
        answer = generate_answer(
            question,
            context
        )

        return answer

    except Exception as error:

        print(f"RAG pipeline error: {type(error).__name__}: {error}")

        raise
