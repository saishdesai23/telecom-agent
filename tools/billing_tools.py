"""LangChain / Claude tool definitions for billing operations."""
from langchain_core.tools import tool


@tool
def get_invoice(customer_id: str, invoice_id: str) -> dict:
    """Retrieve a specific invoice for a customer."""
    raise NotImplementedError


@tool
def list_invoices(customer_id: str) -> list[dict]:
    """List all invoices for a customer."""
    raise NotImplementedError


@tool
def process_payment(customer_id: str, amount: float) -> dict:
    """Process a payment for a customer account."""
    raise NotImplementedError
