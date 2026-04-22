"""Classifies user message intent using the LLM."""
import anthropic
from core.config import settings

_client = anthropic.Anthropic(api_key=settings.anthropic_api_key)

INTENT_PROMPT = """Classify the customer message into one of: billing, technical, account, escalate.
Reply with the single word only.

Message: {message}"""


def classify_intent(message: str) -> str:
    response = _client.messages.create(
        model=settings.model,
        max_tokens=10,
        messages=[{"role": "user", "content": INTENT_PROMPT.format(message=message)}],
    )
    return response.content[0].text.strip().lower()
