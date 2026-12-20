"""
DigitalShield | Participant 3 - Research Knowledge Module
Topic: Online Scams

This module stores the research document as Python data and can export it
as a UTF-8 .txt file for Participant 2's RAG ingestion pipeline.
"""

from pathlib import Path
from datetime import date

DOCUMENT = {
    "id": "online_scams",
    "title": "Online Scams",
    "category": "online_scams",
    "file_name": "online_scams.txt",
    "content": r"""DIGITALSHIELD KNOWLEDGE BASE
TOPIC: ONLINE SCAMS, PHISHING AND FINANCIAL FRAUD
Country: Pakistan
Last verified: 19 December 2026
Document ID: DS-KB-003

1. PURPOSE
This document helps users recognise and respond to online scams, phishing, fake shopping pages, investment/job/prize fraud, impersonation scams and unauthorised digital transactions in Pakistan.

2. COMMON SCAM TYPES
- Phishing: a fake email, SMS, social media message or website attempts to steal passwords, OTPs, PINs or card details.
- Fake customer support: a person pretends to be a bank, wallet, courier, telecom company or government representative.
- Investment/crypto/forex schemes: promises of guaranteed or unusually high returns, pressure to deposit more money, or fake dashboards showing profits.
- Job/task scams: a fake employer asks for registration fees, deposits or repeated payments to unlock earnings.
- Prize/lottery scams: a message claims the user has won a prize but must pay a fee or provide sensitive details.
- Fake online shopping: a seller takes advance payment and does not deliver, sends a different item or disappears.
- Advance-fee fraud: a fraudster demands money to release a loan, parcel, job, inheritance or supposed refund.
- QR/payment scams: a user is tricked into approving a payment or scanning a code that sends money rather than receiving it.
- Family/emergency impersonation: a scammer uses a copied account or cloned voice to demand urgent money.

3. WARNING SIGNS
- Urgent threats, countdowns or pressure to act immediately.
- Requests for OTPs, PINs, passwords, card security codes or remote access to a device.
- Links with misspelled domains or unexpected shortened URLs.
- Offers that sound guaranteed, risk-free or far better than normal market returns.
- Requests to pay a fee before receiving a prize, job, loan or refund.
- Payment to a personal account when the seller claims to be a known company.
- Refusal to provide verifiable business details, receipts or a clear refund policy.
- A caller insists that the user must keep the call secret.

4. IF MONEY HAS BEEN SENT OR AN UNAUTHORISED TRANSACTION OCCURRED
1. Contact the bank, card issuer or wallet provider immediately through the official app, website or number printed on the card/official statement.
2. Ask the provider to block/freeze affected cards, accounts or digital access where appropriate; report the transaction as unauthorised or scam-related and request an investigation/recall where possible. Do not assume recovery is guaranteed.
3. Change exposed passwords and revoke unknown sessions. If the same password was used elsewhere, change it on those services too.
4. Preserve transaction ID, date/time, amount, recipient details, receipts, messages and phone numbers.
5. Report suspected cybercrime to NCCIA at https://complaint.nccia.gov.pk/ or call 1799.
6. If the issue is a banking-service complaint, follow the bank complaint process and the SBP Sunwai escalation route described below.
7. Do not send more money to anyone promising guaranteed recovery of the lost amount.

5. IF YOU CLICKED A SUSPICIOUS LINK
- If you only opened a link but did not enter details or install anything, close it and do not interact further.
- If you entered a password, change it immediately using the genuine website/app, enable multi-factor authentication and sign out other sessions.
- If you shared an OTP, PIN or card details, contact the relevant bank/wallet immediately.
- If you installed an unknown app or granted remote access, disconnect the device from the network if you suspect active compromise, use a trusted device to secure accounts, and seek reputable technical support.
- Do not forward the suspicious link to others. Save a screenshot and the sender details for reporting.

6. EVIDENCE CHECKLIST
- Screenshots of the offer, chat, profile, website and phone number.
- Full website URL and social media account link.
- Bank/wallet name, transaction reference, date/time and amount.
- Recipient account/wallet details shown on the receipt.
- SMS/email alerts and bank statements.
- Seller advertisement, order number, invoice, courier tracking and payment proof.
- A chronological description of events.
Do not edit the original evidence. Share sensitive records only with the relevant official provider or authority through a verified channel.

7. PAKISTAN REPORTING CHANNELS
A. Bank or wallet first:
Contact the bank or payment service provider immediately. Use only contact details from its official website/app or card. Ask for a complaint/reference number and keep it.

B. SBP Sunwai:
The State Bank of Pakistan's Sunwai portal helps consumers route complaints to the relevant forum. The first forum is generally the concerned bank/MFB/DFI's Complaint Management Unit. If the bank does not respond within 45 days or the customer is dissatisfied, the Banking Mohtasib Pakistan may be the next forum, subject to its jurisdiction and applicable rules. Sunwai explains the available route and can direct complaints to banks, Banking Mohtasib Pakistan or SBP in relevant cases.
Portal: https://sunwai.sbp.org.pk/
FAQ: https://sunwai.sbp.org.pk/faq.html

Important: A suspected criminal scam should also be reported to NCCIA. SBP/Sunwai handles banking consumer grievances; it is not a cybercrime investigation agency.

C. NCCIA:
For online fraud, phishing, impersonation or other suspected cybercrime, use https://complaint.nccia.gov.pk/ or call 1799.

D. PTA:
For a telecom-service complaint or relevant unlawful online content, consult https://complaint.pta.gov.pk/. PTA is not the first destination for a disputed bank transfer.

8. PREVENTION
- Never share OTPs, PINs, passwords, CVV or recovery codes.
- Do not install screen-sharing or remote-access apps at a caller's request.
- Verify a business independently before paying. Search for its official website and contact details rather than relying on an advertisement link.
- For urgent requests from relatives or officials, verify by calling a known number.
- Avoid advance payments to unknown sellers; use payment methods with a clear dispute process.
- Be cautious of guaranteed returns and pressure to recruit others.
- Keep transaction alerts enabled where the provider offers them.
- Use strong unique passwords and multi-factor authentication.

9. RELEVANT LEGAL CONTEXT
PECA 2016, as amended, provides a legal framework for specified electronic offences, including electronic fraud and unauthorised access-related conduct. The legal classification depends on the facts and current statutory wording. DigitalShield must not promise a refund, compensation, arrest or prosecution.

10. DIGITALSHIELD RESPONSE RULES
- If money has just been transferred, make immediate contact with the bank/wallet the first action.
- Never request an OTP, PIN, password, full card number or full CNIC in chat.
- Do not publish unverified helpline numbers.
- Clearly distinguish bank complaint escalation from cybercrime reporting.
- State that recovery is not guaranteed and time matters.
- For immediate physical danger, direct the user to Police 15.

11. OFFICIAL SOURCES
[S1] NCCIA cyber information and scam safety guidance:
https://www.nccia.gov.pk/cyber-info.html
[S2] NCCIA complaint portal:
https://complaint.nccia.gov.pk/
[S3] NCCIA helpline and contact information:
https://www.nccia.gov.pk/contact.html
[S4] State Bank of Pakistan, Sunwai portal:
https://sunwai.sbp.org.pk/
[S5] Sunwai FAQs (bank-first route and 45-day escalation information):
https://sunwai.sbp.org.pk/faq.html
[S6] SBP Consumer Protection:
https://www.sbp.org.pk/our-operations/consumer-protection
[S7] Prevention of Electronic Crimes Act, 2016, Pakistan Code:
https://pakistancode.gov.pk/pdffiles/administrator6a061efe0ed5bd153fa8b79b8eb4cba7.pdf
[S8] PTA Complaint Management System:
https://complaint.pta.gov.pk/

Verification note: Sources checked on 19 December 2026. Financial institution procedures and complaint routes may change. Always use the provider's current official contact details.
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
