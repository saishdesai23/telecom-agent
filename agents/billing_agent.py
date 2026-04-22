"""Billing specialist agent — handles invoice, payment, and plan queries."""
from core.state import AgentState


def billing_node(state: AgentState) -> AgentState:
    raise NotImplementedError
