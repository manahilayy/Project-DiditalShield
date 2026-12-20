import pytest
from unittest.mock import MagicMock
from backend import groq_client


def test_missing_api_key(monkeypatch):
    monkeypatch.delenv("GROQ_API_KEY", raising=False)

    with pytest.raises(ValueError, match="GROQ_API_KEY is missing"):
        groq_client.get_groq_client()


def test_get_groq_client(monkeypatch):
    monkeypatch.setenv("GROQ_API_KEY", "test-key")

    mock_client = MagicMock()
    monkeypatch.setattr(groq_client, "Groq", lambda api_key: mock_client)

    client = groq_client.get_groq_client()

    assert client is mock_client


def test_generate_response(monkeypatch):
    mock_client = MagicMock()
    mock_client.chat.completions.create.return_value.choices[0].message.content = (
        "This is a test response."
    )

    monkeypatch.setattr(
        groq_client, "get_groq_client", lambda: mock_client
    )

    response = groq_client.generate_response(
        [{"role": "user", "content": "Hello"}]
    )

    assert response == "This is a test response."
    mock_client.chat.completions.create.assert_called_once()
