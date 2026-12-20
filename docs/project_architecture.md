
# DigitalShield - Project Architecture

## 1. Introduction
DigitalShield is an AI-powered digital rights assistant designed to help Pakistani internet users understand online safety, digital privacy, cybercrime, and digital rights.

## 2. Technology Stack
- Python
- Streamlit
- Groq API
- Retrieval-Augmented Generation (RAG)
- Sentence Transformers
- FAISS
- GitHub

## 3. Project Modules

### Backend
Handles backend functionality, including Groq API integration and digital safety-related response modules.

### RAG
Handles document ingestion, text embeddings, retrieval, and relevant information searching.

### Knowledge Base
Contains information used to provide context for answering user questions.

### Documents
Contains project documentation and information about knowledge sources.

### Tests
Contains test cases for Groq integration, RAG retrieval, and digital safety scenarios.

### Utils
Contains supporting utility functions.

## 4. System Workflow
1. User submits a question through the application.
2. The system processes the question.
3. RAG retrieves relevant information from the knowledge base.
4. The retrieved context is provided to the AI system.
5. Groq generates a response.
6. The response is displayed to the user.

## 5. Testing
Testing includes:
- Groq client testing.
- RAG retrieval testing.
- Manual digital safety scenario testing.

## 6. Conclusion
DigitalShield combines artificial intelligence and information retrieval to provide accessible digital rights and online safety guidance.
