"""Account management agent — handles profile, SIM, and plan changes."""
from core.state import AgentState


def account_node(state: AgentState) -> AgentState:
    raise NotImplementedError
