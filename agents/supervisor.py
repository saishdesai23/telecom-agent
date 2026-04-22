"""Supervisor agent — routes incoming requests to specialist sub-agents."""
from langgraph.graph import StateGraph
from core.state import AgentState


def supervisor_node(state: AgentState) -> AgentState:
    raise NotImplementedError
