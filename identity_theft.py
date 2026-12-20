"""
DigitalShield | Participant 3 - Research Knowledge Module
Topic: Identity Theft

This module stores the research document as Python data and can export it
as a UTF-8 .txt file for Participant 2's RAG ingestion pipeline.
"""

from pathlib import Path
from datetime import date

DOCUMENT = {
    "id": "identity_theft",
    "title": "Identity Theft",
    "category": "identity_theft",
    "file_name": "identity_theft.txt",
    "content": r"""DIGITALSHIELD KNOWLEDGE BASE
TOPIC: IDENTITY THEFT, IMPERSONATION AND COMPROMISED ACCOUNTS
Country: Pakistan
Last verified: 19 December 2026
Document ID: DS-KB-002

1. PURPOSE
This document covers situations where someone uses another person's name, photograph, identity details, account credentials or digital identity without permission. It is general safety information, not a legal finding.

2. COMMON FORMS
- A fake social media profile uses a person's name or photographs.
- Someone takes over an email, messaging, gaming or social media account.
- A fraudster uses another person's CNIC details or personal documents to deceive others.
- A person pretends to be a friend, relative, employer, government official or business.
- A cloned or copied account asks contacts for money, OTPs or sensitive information.
- A compromised email account is used to reset passwords on other services.

3. IMMEDIATE ACTIONS IF AN ACCOUNT IS HACKED
1. Use the platform's official account-recovery process from its genuine app or website.
2. Secure the linked email account first if it may also be compromised.
3. Change affected passwords to new, unique passwords. Do not reuse the old password.
4. Enable multi-factor authentication. Prefer an authenticator app or passkey where supported.
5. Sign out of unknown sessions and review recovery email addresses, phone numbers, connected apps and forwarding rules.
6. Contact your mobile network operator promptly if your SIM stops working unexpectedly or you suspect SIM-swap fraud. Ask the operator to secure the number and explain its official process.
7. Warn friends and family through another trusted channel that the account may be compromised. Ask them not to send money or share codes in response to messages from that account.
8. If financial accounts or payment credentials may be exposed, contact the bank or wallet provider immediately using its official app, website or card documentation.

4. IF SOMEONE CREATED A FAKE PROFILE
- Capture screenshots showing the profile name, handle, profile URL, photographs and any fraudulent messages.
- Copy the exact profile link and note when it was discovered.
- Report the profile to the platform using its impersonation or fake-account reporting option.
- Ask affected contacts to preserve messages they received; avoid asking them to harass or threaten the account.
- Report suspected cybercrime to NCCIA through https://complaint.nccia.gov.pk/ or call 1799.
- Do not pay an unofficial "recovery agent" who promises to remove the account or recover an account for a fee.

5. IDENTITY DOCUMENTS AND PERSONAL DATA
If a CNIC image, passport scan, address, phone number or other identity information has been exposed:
- Identify exactly what information was exposed and where it appeared.
- Preserve the URL, screenshots and any messages showing how it was obtained or used.
- Do not send additional identity documents to unknown people.
- Contact the relevant issuing authority or service provider through its official channel to ask about protective steps.
- If a bank, mobile wallet or SIM account is involved, notify that provider immediately and request that the incident be recorded.
- Watch for unexpected account-opening messages, password resets, SIM changes or financial activity.

6. EVIDENCE TO PRESERVE
- Fake profile URL, username and screenshots.
- Original messages, emails and headers where available.
- Dates, times, phone numbers and email addresses used.
- Account-security alerts and login/session history.
- Platform report reference numbers.
- Bank/wallet statements and transaction IDs if money was involved.
- A short chronological timeline.
Do not alter original evidence. Keep secure backups. Never share passwords, OTPs, PINs, recovery codes or full payment-card details with DigitalShield or a person claiming to investigate.

7. REPORTING IN PAKISTAN
NCCIA:
The National Cyber Crime Investigation Agency is the federal agency for cybercrime complaints and investigations under PECA. Report suspected online impersonation, account compromise or misuse of identity through https://complaint.nccia.gov.pk/ or the published helpline 1799. Confirm current requirements on the official site.

Social media platform:
Use the relevant platform's official impersonation, hacked-account or privacy reporting process. Platform reporting may restrict or remove an account but does not replace a law-enforcement complaint.

Bank or wallet provider:
For financial accounts, notify the provider immediately through its official channel, request blocking or securing of affected access, and obtain a complaint/reference number. Preserve transaction records.

PTA:
Where a complaint concerns a telecom service or relevant unlawful online content, consult PTA's official Complaint Management System: https://complaint.pta.gov.pk/.

8. RELEVANT LEGAL CONTEXT
PECA 2016, as amended, contains offences relating to unauthorised access, interference with information systems/data and specified forms of identity misuse or electronic fraud. Whether a particular event falls within a provision depends on evidence and statutory elements. Do not quote a penalty or assert a specific offence without checking the current official consolidated law.

9. PREVENTION
- Use a different strong password for every important account.
- Enable multi-factor authentication and secure recovery methods.
- Never share OTPs, passwords, PINs or recovery codes, even with someone claiming to be support staff.
- Check account sessions and connected apps periodically.
- Keep devices and apps updated; install apps only from trusted stores.
- Limit public sharing of CNIC images, address, phone number, travel plans and family details.
- Verify urgent requests for money by calling the person on a known number.

10. DIGITALSHIELD RESPONSE RULES
- First establish whether the user still controls the account and whether money or identity documents are at risk.
- Recommend account recovery and provider notification before lengthy explanation.
- Never ask the user to paste credentials or upload sensitive identity documents into the chatbot.
- Do not claim that an account can definitely be recovered or that a fake profile will definitely be removed.
- Distinguish platform impersonation reports from NCCIA complaints.

11. OFFICIAL SOURCES
[S1] NCCIA official cyber information:
https://www.nccia.gov.pk/cyber-info.html
[S2] NCCIA complaint portal:
https://complaint.nccia.gov.pk/
[S3] NCCIA contact directory and helpline:
https://www.nccia.gov.pk/contact.html
[S4] Prevention of Electronic Crimes Act, 2016, Pakistan Code:
https://pakistancode.gov.pk/pdffiles/administrator6a061efe0ed5bd153fa8b79b8eb4cba7.pdf
[S5] PTA Complaint Management System:
https://complaint.pta.gov.pk/

Verification note: Sources checked on 19 December 2026. Follow current provider-specific recovery steps; these can change without notice.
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
