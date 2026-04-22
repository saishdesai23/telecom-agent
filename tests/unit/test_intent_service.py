"""Unit tests for intent classification (mocked LLM)."""
import pytest
from unittest.mock import patch, MagicMock
from services.intent_service import classify_intent


def test_classify_billing():
    mock_response = MagicMock()
    mock_response.content = [MagicMock(text="billing")]
    with patch("services.intent_service._client") as mock_client:
        mock_client.messages.create.return_value = mock_response
        assert classify_intent("Why is my bill so high?") == "billing"
