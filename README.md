# 🛡️ DigitalShield

### Your Digital Rights. Your Protection.

DigitalShield is an AI-powered digital rights assistant designed to help Pakistani internet users understand their digital rights and access practical guidance when facing online harassment, identity theft, online scams, account hacking, or misuse of personal information.

The project combines Retrieval-Augmented Generation (RAG) with a curated knowledge base to provide informative, context-aware responses about digital safety and cybercrime awareness in Pakistan.

---

## ✨ Features

- **AI-Powered Digital Rights Assistance:** Ask questions about digital safety, online abuse, scams and privacy.
- **Retrieval-Augmented Generation (RAG):** Retrieves relevant information from a curated knowledge base to support AI-generated responses.
- **Digital Rights Knowledge Base:** Includes cybersecurity terminology, digital rights resources, guides and relevant Pakistani cybercrime laws.
- **Cybercrime Reporting Guidance:** Helps users understand available reporting channels and possible next steps.
- **Interactive Streamlit Interface:** Provides an accessible interface with navigation and an AI chat assistant.
- **Groq-Powered Response Generation:** Uses the Groq API to generate AI responses.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | User interface |
| Groq API | AI response generation |
| Retrieval-Augmented Generation (RAG) | Knowledge-grounded question answering |
| Sentence Transformers | Text embeddings |
| FAISS | Vector similarity search |
| Git & GitHub | Version control and collaboration |

## 📁 Project Structure

```text
Project-DiditalShield/
│
├── backend/
│   ├── groq_client.py
│   ├── response_handler.py
│   └── ...
│
├── docs/
│
├── knowledge_base/
│   ├── glossary/
│   ├── guides/
│   └── laws/
│
├── rag/
│   ├── app.py
│   ├── ingestion.py
│   ├── embeddings.py
│   ├── retrieval.py
│   ├── generator.py
│   └── rag_pipeline.py
│
├── tests/
│   └── test_cases.py
│
├── utils/
│
├── requirements.txt
├── .env.example
└── README.md
```

*Note: The structure above highlights the main project components. Some folders may contain additional files.*

## ⚙️ Installation and Setup

Follow these steps to run DigitalShield locally.

### 1. Clone the Repository

```bash
git clone https://github.com/manahilayy/Project-DiditalShield.git
```

### 2. Navigate to the Project Directory

```bash
cd Project-DiditalShield
```

### 3. Create a Virtual Environment (Recommended)

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file in the project root directory using `.env.example` as a template.

Add your own Groq API key:

```env
GROQ_API_KEY=your_groq_api_key_here
GROQ_MODEL=openai/gpt-oss-120b
```

Replace the placeholder with your own API key.

**Important:** Never upload your actual `.env` file or API key to GitHub.

### 6. Run the Application

From the project root directory, execute:

```bash
python -m streamlit run rag/app.py
```

The application will open in your browser.

---

## 🧪 Testing

Testing scenarios have been prepared in `tests/test_cases.py` to support the evaluation of DigitalShield.

The prepared scenarios cover:

1. Online harassment
2. Identity theft
3. Online scams
4. Privacy violations
5. Out-of-scope questions
6. Unsupported legal questions

### Running the Test Scenarios

From the project root directory, run:

```bash
python tests/test_cases.py
```

**Testing Note:** This command displays the prepared test scenarios. It does not automatically evaluate AI-generated responses or verify the complete RAG pipeline.

---

## 👥 Team Contributions

DigitalShield is a collaborative project developed by:

| Team Member | Contribution |
|---|---|
| **Manahil Wazir** | Project leadership, Streamlit application and UI development, integration and coordination |
| **Emaan Mubashir** | Retrieval-Augmented Generation (RAG) implementation |
| **Malaika Faryad** | Backend modules for online harassment, scams, identity theft and privacy violations |
| **Eman Ali** | Testing and evaluation |

---

## 🚀 Future Improvements

Potential areas for further development include:

- Expanding the digital rights knowledge base.
- Improving response accuracy and retrieval quality.
- Adding more comprehensive automated testing.
- Enhancing the user interface and accessibility.
- Expanding coverage of Pakistani cybercrime reporting resources.

## ⚖️ Disclaimer

DigitalShield provides general educational information and digital safety guidance. It is not a substitute for professional legal advice, official legal interpretation or assistance from relevant authorities.

Users should verify important legal information through official sources and contact the appropriate authorities when necessary.

---

## 💙 Project

**DigitalShield — Your Digital Rights. Your Protection.**