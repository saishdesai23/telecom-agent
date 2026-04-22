"""Escalation agent — hands off unresolved cases to human agents."""
from core.state import AgentState


def escalation_node(state: AgentState) -> AgentState:
    raise NotImplementedError
