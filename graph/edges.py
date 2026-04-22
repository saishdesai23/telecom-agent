"""Conditional edge functions that determine next node based on state."""
from core.state import AgentState


def route_from_supervisor(state: AgentState) -> str:
    intent_map = {
        "billing": "billing",
        "technical": "technical",
        "account": "account",
    }
    return intent_map.get(state["intent"], "escalation")
