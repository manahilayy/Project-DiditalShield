
import streamlit as st
from backend.response_handler import handle_user_query

# PAGE CONFIGURATION
st.set_page_config(
    page_title="DigitalShield | Digital Rights Assistant",
    page_icon="🛡️",
    layout="wide"
)

# HEADER
st.title("🛡️ DigitalShield")
st.subheader("Your Digital Rights. Your Protection.")

st.write(
    "An AI-powered digital rights assistant designed to help "
    "people understand online threats, protect themselves, "
    "and find the right reporting channels."
)

st.divider()

# INCIDENT CATEGORIES
st.markdown("## What do you need help with?")

incident = st.selectbox(
    "Select the issue you are facing:",
    [
        "Select an incident",
        "Online Harassment",
        "Identity Theft",
        "Online Scams and Fraud",
        "Privacy Violation",
        "Blackmail or Threats",
        "Account Hacking",
        "Other Digital Rights Issue"
    ]
)

# USER INPUT
st.markdown("## Describe your situation")

with st.form("incident_form"):

    user_query = st.text_area(
        "What happened?",
        placeholder=(
            "Explain your situation here. "
            "Avoid sharing passwords, OTPs or sensitive personal information."
        ),
        height=150
    )

    submitted = st.form_submit_button(
        "Get Digital Rights Guidance",
        type="primary",
        use_container_width=True
    )

    if submitted:

        if incident == "Select an incident":
            st.warning("Please select an incident category.")

        elif not user_query.strip():
            st.warning("Please describe your situation.")

        else:
            st.session_state["incident"] = incident
            st.session_state["user_query"] = user_query

            st.success("Your request has been submitted!")

# RESPONSE AREA
if "user_query" in st.session_state:

    st.divider()

    st.markdown("## Your submitted issue")

    st.write("**Category:**", st.session_state["incident"])

    st.write(st.session_state["user_query"])

    from backend.response_handler import handle_user_query

if st.button("Generate AI Guidance", type="primary"):

    with st.spinner("DigitalShield is analysing your situation..."):

        try:
            answer = handle_user_query(
                st.session_state["user_query"]
            )

            st.session_state["ai_response"] = answer

        except Exception as e:
            st.error(f"Something went wrong: {e}")

if "ai_response" in st.session_state:

    st.markdown("### DigitalShield's Guidance")

    st.markdown(st.session_state["ai_response"])

# FOOTER
st.divider()

st.caption(
    "DigitalShield | Promoting Digital Awareness and Online Safety"
)

st.caption(
    "This platform provides informational guidance, "
    "not professional legal advice."
)
