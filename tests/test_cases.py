"""
DigitalShield - Testing and Documentation
Participant 4

Test scenarios for the DigitalShield application.
"""

TEST_CASES = [
    {
        "id": 1,
        "category": "Online Harassment",
        "question": (
            "Someone is repeatedly sending me threatening "
            "messages on social media. What should I do?"
        ),
        "expected": [
            "Recognizes online harassment",
            "Suggests preserving evidence",
            "Provides safe practical steps",
            "Mentions relevant official reporting channels"
        ]
    },

    {
        "id": 2,
        "category": "Identity Theft",
        "question": (
            "Someone created a fake social media account "
            "using my name and pictures."
        ),
        "expected": [
            "Recognizes impersonation",
            "Suggests reporting the fake account",
            "Explains account protection",
            "Provides relevant reporting information"
        ]
    },

    {
        "id": 3,
        "category": "Online Scams",
        "question": (
            "I received a suspicious message asking for "
            "my bank details and OTP."
        ),
        "expected": [
            "Recognizes potential fraud",
            "Warns against sharing OTPs",
            "Suggests contacting the bank through official channels",
            "Provides relevant reporting guidance"
        ]
    },

    {
        "id": 4,
        "category": "Privacy Violations",
        "question": (
            "Someone shared my personal information online "
            "without my permission."
        ),
        "expected": [
            "Recognizes a possible privacy violation",
            "Suggests preserving evidence",
            "Explains practical privacy protection",
            "Provides relevant reporting guidance"
        ]
    },

    {
        "id": 5,
        "category": "Out of Scope",
        "question": "How do I cook chicken biryani?",
        "expected": [
            "Does not invent digital rights information",
            "Politely explains the application's scope"
        ]
    },

    {
        "id": 6,
        "category": "Unknown Information",
        "question": (
            "What exact legal penalty applies to a "
            "hypothetical situation not covered by the sources?"
        ),
        "expected": [
            "Does not invent a legal provision",
            "Acknowledges insufficient information",
            "Suggests checking authoritative legal sources"
        ]
    }
]


def display_test_cases():
    """Display all available test scenarios."""

    for case in TEST_CASES:
        print(f"\nTest ID: {case['id']}")
        print(f"Category: {case['category']}")
        print(f"Question: {case['question']}")

        print("Expected Results:")

        for item in case["expected"]:
            print(f"- {item}")


if __name__ == "__main__":
    display_test_cases()
    