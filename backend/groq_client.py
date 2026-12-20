
import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

# Locate the project's root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Load .env explicitly from the project root
ENV_PATH = BASE_DIR / ".env"

load_dotenv(dotenv_path=ENV_PATH, override=True)


def get_groq_client():

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError(
            f"GROQ_API_KEY is missing. Checked: {ENV_PATH}"
        )

    return Groq(api_key=api_key)


def generate_response(messages):

    client = get_groq_client()

    response = client.chat.completions.create(
        model=os.getenv(
            "GROQ_MODEL",
            "openai/gpt-oss-120b"
        ),
        messages=messages,
        temperature=0.2,
        max_tokens=1200
    )

    return response.choices[0].message.content
