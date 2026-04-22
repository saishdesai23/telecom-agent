"""Orchestrates a chat turn: invokes the LangGraph graph and persists state."""
from graph.builder import build_graph
from graph.checkpointer import get_checkpointer
from core.state import AgentState

_graph = None


def get_graph():
    global _graph
    if _graph is None:
        checkpointer = get_checkpointer()
        _graph = build_graph()
    return _graph


async def process_message(customer_id: str, thread_id: str, message: str) -> dict:
    graph = get_graph()
    config = {"configurable": {"thread_id": thread_id}}
    initial_state = AgentState(
        messages=[{"role": "user", "content": message}],
        customer_id=customer_id,
        intent="",
        context={},
        resolved=False,
    )
    result = await graph.ainvoke(initial_state, config=config)
    return result
