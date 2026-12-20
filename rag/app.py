
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import streamlit as st
from rag.rag_pipeline import ask_question

from backend import (
    online_harassment,
    online_scams,
    identity_theft,
    privacy_violations,
    reporting_channels,
)


# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="DigitalShield | Digital Safety Assistant",
    page_icon="🛡️",
    layout="wide",
)


# ==================================================
# STYLING
# ==================================================

st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg, #f4f7fc, #eaf0fa);
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}

h1, h2, h3 {
    color: #17365d;
}

[data-testid="stSidebar"] {
    background-color: #102b4e;
}

[data-testid="stSidebar"] * {
    color: white;
}

div.stButton > button {
    background-color: #1769aa;
    color: white;
    border: none;
    border-radius: 9px;
    font-weight: 600;
    min-height: 44px;
}

div.stButton > button:hover {
    background-color: #0e4f87;
    color: white;
}

/* HOME PAGE CARDS */

.info-card {
    background-color: white;
    padding: 24px;
    border-radius: 14px;
    border-left: 5px solid #1769aa;

    height: 230px !important;
    min-height: 230px !important;
    max-height: 230px !important;

    width: 100%;
    box-sizing: border-box;
    margin-bottom: 12px;

    display: flex;
    flex-direction: column;
    justify-content: flex-start;

    box-shadow: 0 3px 12px rgba(23, 54, 93, 0.09);
}

.info-card h3 {
    margin-top: 0;
    color: #17365d;
    font-size: 21px;
}

.info-card p {
    color: #455a73;
    line-height: 1.7;
    font-size: 15px;
}

/* HERO */

.hero {
    background: linear-gradient(120deg, #102b4e, #1769aa);
    padding: 35px;
    border-radius: 16px;
    color: white;
    margin-bottom: 25px;
}

.hero h1, .hero p {
    color: white;
}

/* PROMINENT AI INPUT PANEL */

.ai-input-panel {
    background: linear-gradient(135deg, #d8eaff, #edf5ff);
    border: 2px solid #1769aa;
    border-radius: 16px;
    padding: 23px 25px;
    margin: 20px 0 14px 0;
    box-shadow: 0 5px 18px rgba(23, 105, 170, 0.14);
}

.ai-input-panel h3 {
    color: #102f53;
    font-size: 23px;
    margin-top: 0;
    margin-bottom: 8px;
}

.ai-input-panel p {
    color: #405b78;
    font-size: 15px;
    margin-bottom: 0;
}

/* FORM */

[data-testid="stForm"] {
    background: white;
    border: 2px solid #1769aa;
    border-radius: 14px;
    padding: 18px;
    box-shadow: 0 4px 14px rgba(23, 54, 93, 0.10);
    margin-bottom: 15px;
}

[data-testid="stForm"] label {
    color: #17365d !important;
    font-weight: 700;
}

[data-testid="stForm"] input {
    min-height: 48px;
    border-radius: 9px;
    border: 1px solid #9bb8d7;
    font-size: 15px;
}

[data-testid="stFormSubmitButton"] button {
    background-color: #1769aa;
    color: white;
    border-radius: 9px;
    min-height: 48px;
    font-weight: 700;
    font-size: 16px;
}

[data-testid="stFormSubmitButton"] button:hover {
    background-color: #0e4f87;
    color: white;
}

[data-testid="stChatMessage"] {
    border-radius: 12px;
}

/* MOBILE */

@media (max-width: 768px) {
    .hero {
        padding: 24px;
    }

    .info-card {
        height: 230px !important;
        min-height: 230px !important;
        max-height: 230px !important;
    }

    .ai-input-panel {
        padding: 17px;
    }
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# SESSION STATE
# ==================================================

if "page_navigation" not in st.session_state:
    st.session_state.page_navigation = "Home"

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "last_ai_error" not in st.session_state:
    st.session_state.last_ai_error = None


def go_to_page(destination):
    st.session_state.page_navigation = destination


# ==================================================
# NAVIGATION
# ==================================================

PAGES = [
    "Home",
    "AI Assistant",
    "Digital Safety Tips",
    "Cybercrime Reporting Guide",
    "About",
]

page = st.sidebar.radio(
    "Navigation",
    PAGES,
    key="page_navigation",
)

st.sidebar.markdown("---")
st.sidebar.markdown("### 🛡️ DigitalShield")
st.sidebar.caption("Your digital safety companion")


# ==================================================
# BACKEND DOCUMENTS
# ==================================================

DOCUMENT_MODULES = [
    online_harassment,
    online_scams,
    identity_theft,
    privacy_violations,
    reporting_channels,
]

DOCUMENTS = []

for module in DOCUMENT_MODULES:
    try:
        DOCUMENTS.append(module.get_document())
    except Exception as error:
        st.sidebar.warning(
            f"Could not load {module.__name__}: {error}"
        )


# ==================================================
# AI INPUT COMPONENT
# ==================================================

def render_question_input():

    with st.form(
        key="ai_question_form",
        clear_on_submit=True,
    ):

        question = st.text_input(
            "Your question",
            placeholder=(
                "Example: I got scammed on Instagram. What should I do?"
            ),
        )

        submitted = st.form_submit_button(
            "Send Question  ➤",
            use_container_width=True,
        )

    return submitted, question


# ==================================================
# PROCESS AI QUESTION
# ==================================================


def process_question(question):

    st.session_state.last_ai_error = None

    previous_history = list(
        st.session_state.chat_history
    )

    # Include recent conversation so follow-up questions
    # retain their context without requiring a pipeline change.
    conversation_context = ""

    if previous_history:
        conversation_context = "\n".join(
            f"{'User' if message['role'] == 'user' else 'DigitalShield'}: "
            f"{message['content']}"
            for message in previous_history[-8:]
        )

    contextual_question = question

    if conversation_context:
        contextual_question = (
            "Previous conversation:\n"
            + conversation_context
            + "\n\nCurrent question:\n"
            + question
            + "\n\nAnswer the current question using the previous "
              "conversation for context. Do not simply repeat "
              "the previous answer."
        )

    st.session_state.chat_history.append({
        "role": "user",
        "content": question,
    })

    try:
        with st.spinner(
            "DigitalShield is reviewing your question..."
        ):
            answer = ask_question(contextual_question)

    except Exception as error:
        st.session_state.last_ai_error = (
            f"{type(error).__name__}: {error}"
        )

        answer = (
            "I couldn't generate a response this time. "
            "Please check the technical error displayed above."
        )

    st.session_state.chat_history.append({
        "role": "assistant",
        "content": answer,
    })

    st.rerun()


# ==================================================
# HOME
# ==================================================

if page == "Home":

    st.markdown("""
    <div class="hero">
        <h1>🛡️ Welcome to DigitalShield</h1>
        <p>
        Understand digital threats, protect your online identity,
        and learn how to respond to cybercrime.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("Your Digital Safety Starts Here")

    st.write(
        "DigitalShield is an AI-powered digital safety assistant "
        "designed to help users understand online risks and find "
        "practical guidance, particularly in the Pakistani context."
    )

    col1, col2 = st.columns(2, gap="large")

    with col1:

        st.markdown("""
        <div class="info-card">
            <h3>🤖 AI Digital Safety Assistant</h3>
            <p>
            Ask questions about scams, harassment, privacy,
            identity theft and digital rights.
            </p>
        </div>
        """, unsafe_allow_html=True)

        st.button(
            "Ask AI Assistant",
            type="primary",
            on_click=go_to_page,
            args=("AI Assistant",),
            use_container_width=True,
        )

    with col2:

        st.markdown("""
        <div class="info-card">
            <h3>📚 Digital Safety Resources</h3>
            <p>
            Explore information about online threats,
            account protection and cybercrime reporting.
            </p>
        </div>
        """, unsafe_allow_html=True)

        st.button(
            "Explore Safety Tips",
            on_click=go_to_page,
            args=("Digital Safety Tips",),
            use_container_width=True,
        )

    st.markdown("---")
    st.subheader("What Can DigitalShield Help With?")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown("### 🎭")
        st.write("Identity Theft")

    with col2:
        st.markdown("### 🚨")
        st.write("Online Scams")

    with col3:
        st.markdown("### 💬")
        st.write("Online Harassment")

    with col4:
        st.markdown("### 🔒")
        st.write("Privacy Violations")


# ==================================================
# AI ASSISTANT
# ==================================================

elif page == "AI Assistant":

    st.title("🤖 DigitalShield AI Assistant")

    # Show saved technical errors after reruns.
    if st.session_state.last_ai_error:

        st.error(
            "Technical error: "
            + st.session_state.last_ai_error
        )

    # FIRST VISIT: INPUT AT THE TOP

    if not st.session_state.chat_history:

        st.markdown("""
        <div class="ai-input-panel">
            <h3>💬 How can DigitalShield help you?</h3>
            <p>
            Describe what happened or ask a digital safety question.
            You can also ask follow-up questions.
            </p>
        </div>
        """, unsafe_allow_html=True)

        submitted, question = render_question_input()

        if submitted:

            if question.strip():
                process_question(question.strip())
            else:
                st.warning("Please enter a question first.")

        st.info(
            "Your conversation will appear here after you ask "
            "your first question."
        )

    # AFTER FIRST MESSAGE: CONVERSATION FIRST, INPUT AT BOTTOM

    else:

        for message in st.session_state.chat_history:

            with st.chat_message(message["role"]):
                st.markdown(message["content"])

        st.markdown("---")

        st.markdown("""
        <div class="ai-input-panel">
            <h3>💬 Continue your conversation</h3>
            <p>
            Ask a follow-up question or tell DigitalShield more
            about your situation.
            </p>
        </div>
        """, unsafe_allow_html=True)

        submitted, question = render_question_input()

        if submitted:

            if question.strip():
                process_question(question.strip())
            else:
                st.warning("Please enter a question first.")

        if st.button(
            "🗑️ Clear Conversation",
            key="clear_chat",
        ):
            st.session_state.chat_history = []
            st.session_state.last_ai_error = None
            st.rerun()


# ==================================================
# DIGITAL SAFETY TIPS
# ==================================================

elif page == "Digital Safety Tips":

    st.title("🔐 Digital Safety Tips")

    tips = [
        (
            "Use Strong Passwords",
            "Create unique passwords for different accounts."
        ),
        (
            "Enable Two-Factor Authentication",
            "Add another layer of protection to important accounts."
        ),
        (
            "Avoid Suspicious Links",
            "Avoid unexpected links and attachments from unknown sources."
        ),
        (
            "Protect Personal Information",
            "Never share passwords, OTPs or sensitive financial details."
        ),
        (
            "Check Account Activity",
            "Review login activity and remove unfamiliar devices."
        ),
        (
            "Keep Devices Updated",
            "Install trusted software and security updates."
        ),
        (
            "Preserve Evidence",
            "Keep screenshots, messages, links and transaction records "
            "if you experience fraud or harassment."
        ),
    ]

    for title, description in tips:

        with st.expander(title):
            st.write(description)


# ==================================================
# CYBERCRIME REPORTING GUIDE
# ==================================================

elif page == "Cybercrime Reporting Guide":

    st.title("🚨 Cybercrime Reporting Guide")

    st.write("Important steps when experiencing cybercrime:")

    steps = [
        "Stay calm and avoid responding impulsively.",
        "Save screenshots, messages, URLs and relevant evidence.",
        "Do not delete important conversations.",
        "Secure affected accounts and change compromised passwords.",
        "Contact your bank immediately if financial information is involved.",
        "Use the appropriate official reporting channel.",
    ]

    for number, step in enumerate(steps, start=1):
        st.write(f"**{number}.** {step}")

    st.markdown("---")
    st.subheader("DigitalShield Reporting Resources")

    for document in DOCUMENTS:

        title = document.get("title", "Resource")
        content = document.get("content", "")
        filename = document.get(
            "file_name",
            "digitalshield_resource.txt",
        )

        with st.expander(title):

            st.write(content or "No content available.")

            st.download_button(
                "Download Resource",
                data=content,
                file_name=filename,
                mime="text/plain",
                key=f"download_{document.get('id', title)}",
            )

    st.markdown("---")
    st.subheader("Official Reporting")

    st.markdown(
        "[NCCIA Complaint Portal](https://complaint.nccia.gov.pk/)"
    )

    st.caption(
        "Verify current reporting procedures through official channels."
    )


# ==================================================
# ABOUT
# ==================================================

elif page == "About":

    st.title("ℹ️ About DigitalShield")

    st.write("""
    DigitalShield is an AI-powered digital safety and awareness
    project designed to help people understand common cyber threats
    and make safer decisions online.

    It uses Retrieval-Augmented Generation (RAG) to retrieve
    information from its cybersecurity knowledge base before
    generating responses.

    The assistant also uses conversation history to understand
    follow-up questions and provide more relevant guidance.
    """)

    st.markdown("---")
    st.subheader("Core Features")

    st.markdown("""
    - AI-powered digital safety assistance
    - Retrieval-Augmented Generation
    - Conversational follow-up support
    - Cybersecurity knowledge base
    - Digital safety awareness resources
    - Cybercrime reporting guidance
    """)

    st.markdown("---")

    st.caption(
        "DigitalShield | Promoting awareness, privacy and safer digital experiences."
    )
