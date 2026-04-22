"""Shared LangGraph state schema passed between all agent nodes."""
from typing import Annotated, Any
from typing_extensions import TypedDict
from langgraph.graph.message import add_messages


class AgentState(TypedDict):
    messages: Annotated[list, add_messages]
    customer_id: str
    intent: str          # classified intent: billing | technical | account | escalate
    context: dict[str, Any]
    resolved: bool
