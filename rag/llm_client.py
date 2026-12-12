"""
The only module that talks to Gemini. Answer generation is an optional add-on:
nothing here is needed for retrieval, and google-genai is imported only when a
call is actually made.
"""
import os

from config import GEMINI_MODEL

NOT_CONFIGURED = (
    "Answer generation is not configured (the GEMINI_API_KEY environment "
    "variable is not set). The retrieved evidence is shown without a generated "
    "explanation."
)


def _api_key():
    return os.getenv("GEMINI_API_KEY")


def is_configured():
    return bool(_api_key())


def _client():
    from google import genai

    return genai.Client(api_key=_api_key())


def generate(prompt):
    """Return the model's text, or NOT_CONFIGURED without making a call."""
    if not is_configured():
        return NOT_CONFIGURED
    client = _client()
    response = client.models.generate_content(model=GEMINI_MODEL, contents=prompt)
    return response.text


def list_models():
    """Names of the models that can generate content."""
    if not is_configured():
        raise RuntimeError(NOT_CONFIGURED)
    client = _client()
    return [
        model.name
        for model in client.models.list()
        if "generateContent" in (model.supported_actions or [])
    ]
