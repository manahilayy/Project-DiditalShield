"""
DigitalShield | Participant 3 - Research Knowledge Module
Topic: Reporting Channels

This module stores the research document as Python data and can export it
as a UTF-8 .txt file for Participant 2's RAG ingestion pipeline.
"""

from pathlib import Path
from datetime import date

DOCUMENT = {
    "id": "reporting_channels",
    "title": "Reporting Channels",
    "category": "reporting_channels",
    "file_name": "reporting_channels.txt",
    "content": r"""DIGITALSHIELD KNOWLEDGE BASE
TOPIC: OFFICIAL REPORTING CHANNELS AND COMPLAINT PROCEDURES IN PAKISTAN
Country: Pakistan
Last verified: 19 December 2026
Document ID: DS-KB-005

1. PURPOSE
This document maps common digital-rights incidents to relevant official reporting channels in Pakistan. DigitalShield provides guidance and links only. The MVP does not submit complaints on behalf of users.

2. PRIMARY CYBERCRIME AUTHORITY: NCCIA
Full name: National Cyber Crime Investigation Agency
Role: Federal agency responsible for receiving and investigating cybercrime complaints under PECA 2016, as amended.
Official website: https://www.nccia.gov.pk/
Online complaint portal: https://complaint.nccia.gov.pk/
Published cybercrime helpline: 1799
Published email: helpdesk@nccia.gov.pk
Contact/office directory: https://www.nccia.gov.pk/contact.html

When relevant:
- Online harassment, cyberstalking and threats.
- Fake profiles, impersonation and identity misuse.
- Hacked accounts or suspected unauthorised access.
- Online blackmail and suspected image-based abuse.
- Phishing, online scams and electronic financial fraud.
- Misuse or unauthorised disclosure of personal information where a cybercrime may be involved.

General complaint preparation:
1. Write a clear chronological account: what happened, when it started, which platform/account was involved and what harm occurred.
2. Preserve screenshots, URLs, usernames, phone numbers, emails and transaction references.
3. Keep original evidence and a secure backup.
4. Open the official NCCIA complaint portal and follow the current form instructions.
5. Provide accurate information and submit only through the genuine official website.
6. Save the complaint acknowledgement/reference number and use official follow-up options.
7. If uncertain, call 1799 or consult the official contact directory.

The live complaint form may request personal and incident information. Users should ensure they are on the genuine government portal before entering CNIC or contact details. DigitalShield must never collect these details itself.

3. TELECOMMUNICATIONS AND ONLINE CONTENT: PTA
Full name: Pakistan Telecommunication Authority
Official website: https://www.pta.gov.pk/
Complaint Management System: https://complaint.pta.gov.pk/
Relevant uses:
- Complaints related to telecom services.
- Complaints concerning unlawful online content through the applicable PTA CMS category and process.

PTA CMS user manual:
https://complaint.pta.gov.pk/Usermanual/User_Manual_CMS_Web.pdf

The manual describes an unlawful online content complaint flow that can request the complaint category, platform, whether the content was already reported to the application, a description, the online link and supporting evidence. Users must follow the current portal rather than relying solely on an older manual.

PTA is not the cybercrime investigation authority. For suspected offences such as stalking, blackmail, impersonation or unauthorised access, users should also contact NCCIA.

4. BANKING AND DIGITAL PAYMENT FRAUD: BANK, SBP SUNWAI AND BANKING MOHTASIB
First step:
Contact the concerned bank, microfinance bank or digital payment provider immediately using its official app, website or card documentation. Report unauthorised transactions or suspected fraud. Ask the provider to secure affected access, investigate the transaction and issue a complaint/reference number. Do not assume a transfer can be reversed.

State Bank of Pakistan consumer guidance:
https://www.sbp.org.pk/our-operations/consumer-protection

SBP Sunwai portal:
https://sunwai.sbp.org.pk/
Sunwai FAQs:
https://sunwai.sbp.org.pk/faq.html

General escalation route:
- The concerned bank/MFB/DFI's Complaint Management Unit is generally the first forum.
- If the bank does not respond within 45 days or the customer is dissatisfied with the outcome, the Banking Mohtasib Pakistan may be the next forum, subject to jurisdiction and applicable requirements.
- Sunwai helps route complaints to the appropriate forum, which may include the bank, Banking Mohtasib Pakistan or SBP in relevant cases.
- Microfinance-related complaints and other cases may follow different jurisdictional routes; consult Sunwai/SBP guidance.

A banking complaint and a cybercrime complaint are different. If a scammer used online deception or unauthorised access, report the suspected cybercrime to NCCIA as well as notifying the bank.

5. IMMEDIATE PHYSICAL DANGER
- Police emergency: 15.
- Rescue/ambulance: 1122 where available in the area.
These are emergency services, not cybercrime complaint portals. If a user is in immediate danger, safety comes before completing an online form.

6. PLATFORM REPORTING
Social media, messaging and marketplace platforms may provide reporting routes for:
- Impersonation/fake accounts.
- Harassment, bullying and threats.
- Non-consensual intimate imagery.
- Hacked accounts.
- Fraudulent sellers, phishing or scam messages.
Users should report the specific account/content through the genuine app or official website and save the confirmation/reference. Platform moderation does not replace reporting a suspected offence to NCCIA.

7. WHICH CHANNEL SHOULD THE USER CHOOSE?
- Someone is threatening or stalking me online: preserve evidence; NCCIA. Police 15 if immediate physical danger.
- Someone created a fake profile using my photos: platform impersonation report plus NCCIA.
- My account was hacked: platform recovery/security process plus NCCIA if unauthorised access or related crime is suspected.
- I sent money to an online scammer: contact bank/wallet immediately; NCCIA for suspected cybercrime; use Sunwai for a banking-service grievance and escalation.
- My private information or images were posted: preserve URLs/screenshots; platform privacy/content report; NCCIA where suspected cybercrime is involved; PTA where the relevant unlawful-content process applies.
- I have a telecom service complaint: PTA CMS.
- I am in immediate physical danger: Police 15; Rescue 1122 for medical emergency where available.

8. EVIDENCE PACKING CHECKLIST
Before making a complaint, where safe and practical, prepare:
- Full name and contact details for the official form (do not provide these to DigitalShield).
- Incident date/time and chronological description.
- Platform name, profile URL, post URL, usernames and phone/email identifiers.
- Original screenshots and relevant messages.
- Transaction receipts, bank statements and transaction IDs for financial incidents.
- Platform report confirmation and service-provider complaint number, if any.
- A list of actions already taken.
Never alter original evidence. Do not publicly post private evidence or send passwords/OTPs to anyone.

9. IMPORTANT WARNINGS
- Use only official government, bank and platform websites. Search advertisements and messages may imitate official portals.
- No one should charge an unofficial fee to "guarantee" an NCCIA case, arrest, account recovery or refund.
- Do not share passwords, OTPs, PINs, CVV, recovery codes or full card details.
- Do not submit false or exaggerated information. Keep the complaint factual.
- DigitalShield does not file complaints, contact authorities, remove content or guarantee an outcome.
- Reporting links, contact details and eligibility rules may change. Re-check the official page at the time of use.

10. OFFICIAL SOURCES
[S1] NCCIA official website:
https://www.nccia.gov.pk/
[S2] NCCIA online complaint portal:
https://complaint.nccia.gov.pk/
[S3] NCCIA contact directory and published helpline:
https://www.nccia.gov.pk/contact.html
[S4] NCCIA cyber information and evidence guidance:
https://www.nccia.gov.pk/cyber-info.html
[S5] PTA Complaint Management System:
https://complaint.pta.gov.pk/
[S6] PTA CMS user manual:
https://complaint.pta.gov.pk/Usermanual/User_Manual_CMS_Web.pdf
[S7] State Bank of Pakistan Consumer Protection:
https://www.sbp.org.pk/our-operations/consumer-protection
[S8] SBP Sunwai portal:
https://sunwai.sbp.org.pk/
[S9] Sunwai FAQs:
https://sunwai.sbp.org.pk/faq.html
[S10] Prevention of Electronic Crimes Act, 2016, Pakistan Code:
https://pakistancode.gov.pk/pdffiles/administrator6a061efe0ed5bd153fa8b79b8eb4cba7.pdf

Verification note: Sources checked on 19 December 2026. Confirm live availability, contact details and procedures before giving users time-sensitive instructions.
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
