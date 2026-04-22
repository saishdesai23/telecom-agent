"""Assembles the LangGraph state machine from agent nodes and edges."""
from langgraph.graph import StateGraph, END
from core.state import AgentState
from agents.supervisor import supervisor_node
from agents.billing_agent import billing_node
from agents.technical_agent import technical_node
from agents.account_agent import account_node
from agents.escalation_agent import escalation_node
from graph.edges import route_from_supervisor


def build_graph() -> StateGraph:
    g = StateGraph(AgentState)

    g.add_node("supervisor", supervisor_node)
    g.add_node("billing", billing_node)
    g.add_node("technical", technical_node)
    g.add_node("account", account_node)
    g.add_node("escalation", escalation_node)

    g.set_entry_point("supervisor")
    g.add_conditional_edges("supervisor", route_from_supervisor)

    for node in ("billing", "technical", "account", "escalation"):
        g.add_edge(node, END)

    return g.compile()
