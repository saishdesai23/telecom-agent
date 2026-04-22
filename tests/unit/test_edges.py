"""Unit tests for LangGraph edge routing logic."""
import pytest
from graph.edges import route_from_supervisor


@pytest.mark.parametrize("intent,expected", [
    ("billing", "billing"),
    ("technical", "technical"),
    ("account", "account"),
    ("unknown", "escalation"),
    ("", "escalation"),
])
def test_route_from_supervisor(intent, expected):
    state = {"intent": intent, "messages": [], "customer_id": "c1", "context": {}, "resolved": False}
    assert route_from_supervisor(state) == expected
