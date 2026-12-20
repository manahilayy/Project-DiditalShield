"""
DigitalShield | Participant 3 - Research Knowledge Module
Topic: Privacy Violations

This module stores the research document as Python data and can export it
as a UTF-8 .txt file for Participant 2's RAG ingestion pipeline.
"""

from pathlib import Path
from datetime import date

DOCUMENT = {
    "id": "privacy_violations",
    "title": "Privacy Violations",
    "category": "privacy_violations",
    "file_name": "privacy_violations.txt",
    "content": r"""DIGITALSHIELD KNOWLEDGE BASE
TOPIC: PRIVACY VIOLATIONS, PERSONAL DATA MISUSE AND UNWANTED DISCLOSURE
Country: Pakistan
Last verified: 19 December 2026
Document ID: DS-KB-004

1. PURPOSE
This document covers unauthorised exposure, collection, sharing or misuse of personal information online. It provides practical privacy-protection steps and explains relevant Pakistani reporting routes. It is not a legal opinion.

2. WHAT MAY COUNT AS A PRIVACY PROBLEM
- Publishing someone's phone number, home address, CNIC image or other identifying details without permission (often called doxxing).
- Sharing private photographs, videos, chats or documents without consent.
- Accessing or disclosing another person's account or private communications without permission.
- Collecting personal information through deceptive forms, fake websites or phishing.
- Exposing customer, employee or student information through a data breach.
- Tracking or monitoring a person through location-sharing features, spyware or account access.
- Using personal data to impersonate, threaten, blackmail or defraud someone.

Not every collection or sharing of information is automatically unlawful. Context, consent, purpose, applicable law and the conduct involved matter.

3. IMMEDIATE ACTIONS
1. If disclosure creates an immediate physical safety risk, contact Police 15 and move to a safe location.
2. Preserve evidence: screenshots, page URLs, account names, dates and messages. Avoid reposting the exposed information.
3. Report the content to the platform under privacy, harassment, doxxing or non-consensual intimate content policies.
4. If an account is compromised, change its password from a trusted device, enable multi-factor authentication and sign out unknown sessions.
5. If identity or financial information is exposed, notify the relevant bank, wallet, telecom operator or service provider through its official channel.
6. Ask the organisation that holds the information to explain the incident, secure the affected account/data and provide a complaint reference. Do not send more sensitive information than necessary.
7. Report suspected cybercrime to NCCIA through its official portal or helpline.

4. PERSONAL DATA SAFETY CHECKLIST
- Review social-media privacy, tagging, search and location settings.
- Remove unnecessary public access to phone numbers, addresses, identity documents and family information.
- Disable location sharing that is not needed; check who can see live location.
- Review app permissions, browser extensions and connected third-party applications.
- Use unique passwords and multi-factor authentication.
- Keep operating systems, browsers and apps updated.
- Avoid uploading identity documents to unknown websites or sending them through unverified accounts.
- Use secure networks for sensitive account activity; avoid unknown public Wi-Fi for banking.
- Before sharing a document, consider whether unnecessary details can be redacted. Keep an unaltered original privately if it may be needed as evidence.

5. EVIDENCE TO PRESERVE
- Exact URL where the information appears.
- Full screenshots showing context, account name and date/time.
- Messages or emails explaining how the data was obtained or shared.
- Names of affected services or organisations and any incident notifications.
- Platform report IDs and correspondence with the organisation.
- A timeline of discovery, exposure and steps taken.
- If money or accounts are involved, transaction records and provider complaint numbers.
Keep evidence private and secure. Do not send intimate images or full identity documents to DigitalShield.

6. PAKISTANI LEGAL AND POLICY CONTEXT
PECA 2016, as amended, addresses specified electronic offences, including unauthorised access to information systems/data and certain forms of harmful or non-consensual image-related conduct. Whether a specific privacy incident falls within PECA or another law depends on the facts and the current law.

The Ministry of IT & Telecommunication's legislation page lists the Personal Data Protection Bill 2020 as a DRAFT. Therefore, DigitalShield must not describe that draft bill as an enacted, currently operative comprehensive personal-data-protection law. Re-check the Ministry's legislation page for any later status change before making legal claims.

Official legislation status page:
https://www.moitt.gov.pk/Legislations

7. WHERE TO REPORT
A. NCCIA:
For suspected cybercrime such as unauthorised access, identity misuse, threats or non-consensual distribution that may constitute an offence, use https://complaint.nccia.gov.pk/ or call the published helpline 1799. Provide a factual timeline and relevant links/evidence.

B. Platform:
Use the platform's privacy, account security or content-removal reporting process. Preserve the report confirmation. Platform action does not replace a law-enforcement complaint.

C. Relevant organisation or service provider:
If a bank, telecom company, school, employer, website or other organisation holds the data, contact its official privacy/security or complaint channel. Ask what information was affected and what protective steps are available.

D. PTA:
For relevant unlawful online content or telecom-service complaints, use the PTA Complaint Management System:
https://complaint.pta.gov.pk/
PTA's online-content complaint process asks for information such as category, platform, whether the user already reported to the application, a description, the content link and supporting evidence. Check the current portal instructions.

8. DIGITALSHIELD RESPONSE RULES
- Do not tell a user that Pakistan has a fully enacted Personal Data Protection Act based only on the draft bill.
- Do not assume all data exposure is a criminal offence.
- Avoid requesting or repeating sensitive personal data in the chatbot response.
- Do not ask the user to upload intimate images, passwords, OTPs, full CNIC scans or financial credentials.
- Separate platform removal requests, organisational privacy complaints and NCCIA criminal complaints.
- Give the user practical account-security steps and encourage prompt notification to affected providers.

9. OFFICIAL SOURCES
[S1] Ministry of IT & Telecommunication, legislation list (Personal Data Protection Bill 2020 marked Draft):
https://www.moitt.gov.pk/Legislations
[S2] Prevention of Electronic Crimes Act, 2016, Pakistan Code:
https://pakistancode.gov.pk/pdffiles/administrator6a061efe0ed5bd153fa8b79b8eb4cba7.pdf
[S3] NCCIA cyber information:
https://www.nccia.gov.pk/cyber-info.html
[S4] NCCIA complaint portal:
https://complaint.nccia.gov.pk/
[S5] NCCIA official contact directory:
https://www.nccia.gov.pk/contact.html
[S6] PTA Complaint Management System:
https://complaint.pta.gov.pk/
[S7] PTA CMS user manual (unlawful online content complaint fields):
https://complaint.pta.gov.pk/Usermanual/User_Manual_CMS_Web.pdf

Verification note: Sources checked on 19 December 2026. The status of bills, laws and complaint procedures must be re-checked against official sources before deployment.
""",
}

def get_document() -> dict:
    """Return this knowledge document in a consistent structure."""
    return DOCUMENT.copy()

def write_txt(output_dir=None) -> Path:
    """
    Export the document as a UTF-8 text file.

    Args:
        output_dir: Optional destination folder. If omitted, writes to
                    the project's DigitalShield/knowledge_base directory.
    """
    if output_dir is None:
        output_dir = Path(__file__).resolve().parent.parent / "knowledge_base"
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    file_path = output_path / DOCUMENT["file_name"]
    file_path.write_text(DOCUMENT["content"].strip() + "\\n", encoding="utf-8")
    return file_path

if __name__ == "__main__":
    created_file = write_txt()
    print(f"Knowledge-base file created: {created_file}")
