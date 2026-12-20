from rag.ingestion import load_documents, chunk_documents
from rag.embeddings import create_embeddings
from rag.retrieval import create_index, search_index
from rag.generator import generate_answer


# Load knowledge base
documents = load_documents("knowledge_base")

# Split documents into chunks
chunks = chunk_documents(documents)

# Generate embeddings
embeddings = create_embeddings(chunks)

# Create FAISS index
index = create_index(embeddings)


def ask_question(question):

    # Retrieve relevant information
    results = search_index(
        index,
        question,
        chunks,
        k=3
    )

    # Prepare context
    context = "\n".join(
        [result["text"] for result in results]
    )

    # Generate final answer
    answer = generate_answer(
        question,
        context
    )

    return answer