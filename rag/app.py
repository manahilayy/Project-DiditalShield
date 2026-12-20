import streamlit as st
from rag_pipeline import ask_question

st.set_page_config(
    page_title="DigitalShield | Digital Rights Assistant",
    page_icon="🛡️",
    layout="wide"
)

# Professional styling
st.markdown("""
<style>
.stApp {
    background-color: #f5f8fc;
}
.block-container {
    padding-top: 2rem;
}
.hero {
    background: linear-gradient(120deg, #102b50, #176b87);
    padding: 45px 30px;
    border-radius: 18px;
    color: white;
    text-align: center;
}
.hero h1 {
    color: white;
    font-size: 42px;
}
.hero p {
    color: #e5f1fa;
    font-size: 18px;
}
.section-title {
    color: #123456;
    font-size: 25px;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

# Sidebar
st.sidebar.title("🛡️ DigitalShield")
st.sidebar.caption("Your Digital Safety Partner")

page = st.sidebar.radio(
    "Navigation",
    [
        "Home",
        "AI Assistant",
        "Digital Safety Tips",
        "Cybercrime Reporting Guide",
        "About"
    ]
)

# HOME PAGE
if page == "Home":

    st.markdown("""
    <div class="hero">
        <h1>🛡️ DigitalShield</h1>
        <p>Your AI-Powered Digital Rights Assistant</p>
        <p>Stay Safe. Stay Informed. Stay Protected.</p>
    </div>
    """, unsafe_allow_html=True)

    st.write("")
    st.markdown('<p class="section-title">Protect Yourself in the Digital World</p>',
                unsafe_allow_html=True)

    st.write(
        "DigitalShield helps Pakistani internet users understand "
        "digital rights, online harassment, cybercrime and online safety."
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.info("🛡️ **Online Harassment**\n\nLearn how to respond to cyberbullying and threats.")

    with col2:
        st.info("🔒 **Identity Protection**\n\nUnderstand how to protect personal information.")

    with col3:
        st.info("⚠️ **Online Scams**\n\nLearn how to recognize suspicious online activity.")

    st.write("")
    if st.button("Ask AI Assistant", type="primary"):
        st.session_state["selected_page"] = "AI Assistant"
        st.rerun()

#  AI ASSISTANT PAGE
elif page == "AI Assistant":

    st.title("💬 DigitalShield AI Assistant")
    st.write("Ask questions about online safety and digital rights.")

    # Initialize chat history
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    question = st.text_area(
        "Enter your question:",
        placeholder="Example: What should I do if someone harasses me online?"
    )

    if st.button("Get Answer", type="primary"):

        if question.strip():

            with st.spinner("DigitalShield is preparing your answer..."):

                try:
                    answer = ask_question(question)

                    st.session_state.chat_history.append({
                        "question": question,
                        "answer": answer
                    })

                except Exception as e:
                    st.error(f"Error: {e}")

        else:
            st.warning("Please enter a question.")

    # Display chat history
    st.subheader("📚 Chat History")

    if st.session_state.chat_history:

        for i, chat in enumerate(reversed(st.session_state.chat_history), 1):

            with st.expander(f"Question {i}: {chat['question']}"):

                st.markdown("**Your Question:**")
                st.write(chat["question"])

                st.markdown("**DigitalShield Response:**")
                st.write(chat["answer"])

        if st.button("Clear Chat History"):
            st.session_state.chat_history = []
            st.rerun()

    else:
        st.info("Your previous questions will appear here.")
# SAFETY TIPS PAGE
elif page == "Digital Safety Tips":

    st.title("🔐 Digital Safety Tips")

    st.subheader("1. Protect Your Personal Information")
    st.write("Avoid sharing passwords, OTPs and sensitive personal information.")

    st.subheader("2. Use Strong Passwords")
    st.write("Create unique passwords and enable two-factor authentication.")

    st.subheader("3. Avoid Online Scams")
    st.write("Do not click suspicious links or share banking details with unknown people.")

    st.subheader("4. Report Online Harassment")
    st.write("Save screenshots and relevant links before reporting abusive content.")

    st.subheader("5. Secure Your Social Media")
    st.write("Review privacy settings and block suspicious accounts.")

# CYBERCRIME REPORTING GUIDE
elif page == "Cybercrime Reporting Guide":

    st.title("🇵🇰 Pakistan Cybercrime Reporting Guide")

    st.write(
        "Learn how to report online harassment, scams, "
        "identity theft and other cybercrimes in Pakistan."
    )

    st.warning(
        "This is an educational guide. It does not submit "
        "complaints on your behalf."
    )

    st.subheader("1. Where to Report Cybercrime")

    st.write("National Cyber Crime Investigation Agency (NCCIA)")

    st.markdown("**Helpline:** 1799")

    st.link_button(
        "Visit Official NCCIA Complaint Portal",
        "https://complaint.nccia.gov.pk/"
    )

    st.link_button(
        "Visit NCCIA Official Website",
        "https://www.nccia.gov.pk/"
    )

    st.divider()

    st.subheader("2. How to Report a Cybercrime")

    st.write("Follow these steps:")

    st.markdown("""
    1. Save screenshots of messages and suspicious activity.
    2. Record dates, times and usernames.
    3. Save relevant profile links and URLs.
    4. Keep transaction receipts if money is involved.
    5. Contact NCCIA through its official helpline or portal.
    6. Provide accurate information when submitting your complaint.
    """)

    st.divider()

    st.subheader("3. Types of Cybercrime")

    with st.expander("Online Harassment"):
        st.write(
            "Save threatening messages, screenshots and profile links. "
            "Report the incident to NCCIA."
        )

    with st.expander("Online Scams and Financial Fraud"):
        st.write(
            "Contact your bank or digital wallet provider immediately. "
            "Keep transaction IDs and payment receipts."
        )

    with st.expander("Identity Theft"):
        st.write(
            "Save evidence of fake profiles or misuse of personal details. "
            "Report the account to the platform and NCCIA."
        )

    with st.expander("Online Blackmail"):
        st.write(
            "Do not pay or send additional information. Preserve evidence "
            "and seek help through official reporting channels."
        )

    st.divider()

    st.subheader("4. Emergency Help")

    st.error(
        "If you are in immediate physical danger, call Police 15."
    )

    st.write("Rescue and ambulance: 1122, where available.")

    st.divider()

    st.subheader("5. Important Safety Advice")

    st.markdown("""
    - Never share your password or OTP.
    - Do not pay unknown people claiming they can remove complaints.
    - Keep original evidence safe.
    - Use official government websites only.
    - Do not share sensitive personal information unnecessarily.
    """)

    st.caption(
        "Information provided for educational purposes. "
        "Verify current procedures with NCCIA."
    )

# ABOUT PAGE
elif page == "About":

    st.title("About DigitalShield")

    st.write("""
    DigitalShield is an AI-powered digital rights assistance platform
    designed for Pakistani internet users.

    Its purpose is to help users understand online harassment,
    identity theft, online scams and digital safety.

    **Technology Used:**
    - Python
    - Streamlit
    - Retrieval-Augmented Generation (RAG)
    - FAISS
    - Groq API
    """)

# Footer
st.divider()
st.caption("DigitalShield | AI-Powered Digital Rights Assistant | Pakistan")