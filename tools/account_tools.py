"""Tool definitions for account management operations."""
from langchain_core.tools import tool


@tool
def get_account_details(customer_id: str) -> dict:
    """Fetch current account details for a customer."""
    raise NotImplementedError


@tool
def update_plan(customer_id: str, new_plan: str) -> dict:
    """Change a customer's service plan."""
    raise NotImplementedError


@tool
def suspend_account(customer_id: str, reason: str) -> dict:
    """Suspend a customer account."""
    raise NotImplementedError
