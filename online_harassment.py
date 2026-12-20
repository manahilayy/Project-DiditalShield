"""
DigitalShield | Participant 3 - Research Knowledge Module
Topic: Online Harassment

This module stores the research document as Python data and can export it
as a UTF-8 .txt file for Participant 2's RAG ingestion pipeline.
"""

from pathlib import Path
from datetime import date

DOCUMENT = {
    "id": "online_harassment",
    "title": "Online Harassment",
    "category": "online_harassment",
    "file_name": "online_harassment.txt",
    "content": r"""DIGITALSHIELD KNOWLEDGE BASE
TOPIC: ONLINE HARASSMENT, CYBERBULLYING, CYBERSTALKING AND IMAGE-BASED ABUSE
Country: Pakistan
Last verified: 19 December 2026
Document ID: DS-KB-001

1. PURPOSE AND SCOPE
This document provides general safety and reporting information for people experiencing abusive, threatening, humiliating or repeated unwanted behaviour through social media, messaging applications, email, websites or other digital services. Examples include cyberbullying, repeated unwanted contact, threats, stalking, blackmail and non-consensual sharing or threats to share intimate material.

The exact legal classification depends on the facts and applicable law. DigitalShield must not automatically label every rude message or disagreement as a criminal offence.

2. COMMON FORMS AND WARNING SIGNS
- Repeated unwanted messages, calls or attempts to contact someone after they have clearly asked the sender to stop.
- Threatening, intimidating, humiliating or abusive posts, comments or direct messages.
- Monitoring someone's online activity or using digital tools to track them.
- Sharing, or threatening to share, a person's photographs, videos, private messages or personal information without consent.
- Threatening to publish private material unless the victim pays money, sends more material or complies with demands.
- Coordinated harassment by multiple accounts, including impersonation or targeted public humiliation.

3. IMMEDIATE SAFETY ACTIONS
1. If there is an immediate physical threat, move to a safer place and contact local police through 15. For a medical emergency, use Rescue 1122 where available.
2. Do not retaliate, threaten the other person, or agree to meet them alone.
3. Preserve evidence before blocking or deleting anything. Save complete screenshots showing account name, profile URL, message, date and time.
4. Copy post, profile and message URLs. Record usernames, phone numbers, email addresses and relevant dates.
5. If safe, use the platform's report function for harassment, threats, impersonation or non-consensual intimate content. Restrict, mute or block the account after evidence is secured.
6. If blackmail is involved, do not pay or send more material. Payment may lead to further demands. Preserve the conversation and report it.
7. Tell a trusted person. If the affected person is a child, involve a safe parent, guardian or appropriate child-protection professional.

4. EVIDENCE CHECKLIST
- Original screenshots or screen recordings, with visible date/time and account identifiers where possible.
- Direct links to posts, profiles, groups or public content.
- Message exports or copies of relevant conversations, where the platform permits.
- Phone numbers, email addresses and account handles used by the sender.
- A chronological incident log: what happened, when, where, and any witnesses.
- Any threats, payment demands, transaction receipts or contact with the platform.
Keep original files unchanged. Store a backup in a secure location. Do not publicly repost intimate material as proof. Do not attempt to hack, access or expose the other person's account.

5. PAKISTANI LEGAL AND REPORTING CONTEXT
The Prevention of Electronic Crimes Act, 2016 (PECA), as amended, is Pakistan's federal legal framework addressing specified electronic offences. The official Pakistan Code text includes provisions concerning cyberstalking (section 24) and offences involving modesty of a natural person and minor (section 21). The precise elements, exceptions and penalties must be checked in the current official statute; the AI must not infer that a section applies solely from a short user description.

NCCIA (National Cyber Crime Investigation Agency) is the federal agency currently responsible for receiving and investigating cybercrime complaints under PECA. Its official complaint portal is https://complaint.nccia.gov.pk/ and its published cybercrime helpline is 1799. Users may also consult https://www.nccia.gov.pk/ for current instructions and office details.

PTA's Complaint Management System may be relevant for complaints about unlawful online content or telecommunications services. PTA is not a substitute for reporting a suspected criminal offence to NCCIA. Official portal: https://complaint.pta.gov.pk/

6. REPORTING STEPS
A. NCCIA:
- Prepare a factual, chronological description of the incident.
- Keep screenshots, profile/post links, account identifiers and any related records ready.
- Use the official portal at https://complaint.nccia.gov.pk/ or call 1799 for guidance.
- Follow the instructions shown on the official portal. Keep the complaint reference or acknowledgement for follow-up.
B. Platform:
- Report the specific post, account or message under the closest available category.
- Save the platform report/confirmation details.
C. PTA (where relevant):
- For unlawful online content complaints, consult the PTA CMS and its current instructions at https://complaint.pta.gov.pk/.

7. PREVENTION AND ACCOUNT SAFETY
- Make personal accounts private where appropriate and review followers, tags and location-sharing settings.
- Use unique passwords and multi-factor authentication.
- Avoid publishing live location, private contact details or identity documents.
- Review app permissions and active account sessions.
- Do not open suspicious links or files sent by unknown accounts.

8. DIGITALSHIELD RESPONSE RULES
- Be empathetic and non-judgmental. Do not blame the victim.
- Ask only for information needed to guide the user. Never request passwords, OTPs, full card numbers or copies of intimate images.
- Prioritise immediate physical safety.
- Explain that platform reporting and law-enforcement reporting are different processes.
- Do not promise that content will be removed or that a complaint will lead to prosecution.
- If the user is unsure whether conduct is illegal, explain the uncertainty and direct them to NCCIA or qualified legal assistance.

9. OFFICIAL SOURCES
[S1] National Cyber Crime Investigation Agency (NCCIA), official cyber information and safety guidance:
https://www.nccia.gov.pk/cyber-info.html
[S2] NCCIA official complaint registration portal:
https://complaint.nccia.gov.pk/
[S3] NCCIA official contact and office directory (helpline 1799):
https://www.nccia.gov.pk/contact.html
[S4] Prevention of Electronic Crimes Act, 2016, Pakistan Code (official statute; check amended text):
https://pakistancode.gov.pk/pdffiles/administrator6a061efe0ed5bd153fa8b79b8eb4cba7.pdf
[S5] PTA Complaint Management System:
https://complaint.pta.gov.pk/

Verification note: Sources checked on 19 December 2026. Laws, portal workflows and contact details can change. Re-check official sources before displaying time-sensitive instructions.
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
