# 🛡️ DigitalShield

### Your Digital Rights. Your Protection.

DigitalShield is an AI-powered digital rights assistant designed to help Pakistani internet users understand their digital rights and find guidance when facing online harassment, identity theft, scams, account hacking, or misuse of personal information.

## Features

- AI-powered digital rights assistance
- Retrieval-Augmented Generation (RAG) for knowledge-based responses
- Digital rights glossary and reference materials
- Guidance on reporting cybercrime and online abuse
- Groq-powered AI response generation

## Technology Stack

- Python
- Streamlit
- Groq API
- Retrieval-Augmented Generation (RAG)
- Sentence Transformers
- FAISS
- GitHub

## Project Structure

- `app.py` — Main Streamlit application
- `backend/` — AI response handling and Groq integration
- `knowledge_base/` — Glossary, laws, and reference documents
- `rag/` — Document processing, embeddings, retrieval, and RAG pipeline
- `utils/` — Helper functions
- `tests/` — Project tests
- `docs/` — Project documentation

## Setup

1. Clone the repository.
2. Install dependencies:

   `pip install -r requirements.txt`

3. Create a `.env` file using `.env.example` as a template.
4. Add your own Groq API key to `.env`.
5. Run the application:

   `streamlit run app.py`

## Important

DigitalShield provides general educational information and guidance. It is not a substitute for professional legal advice or official authorities.

## Team Collaboration

This project is developed collaboratively. Individual modules are maintained by assigned team members and integrated into the main application.