"""Business logic layer for customer operations."""
from sqlalchemy.ext.asyncio import AsyncSession
from db.repositories.customer_repo import CustomerRepository
from db.models.customer import Customer
from core.exceptions import CustomerNotFoundError


async def fetch_customer(customer_id: str, db: AsyncSession) -> Customer:
    repo = CustomerRepository(db)
    customer = await repo.get_by_id(customer_id)
    if not customer:
        raise CustomerNotFoundError(f"Customer {customer_id} not found")
    return customer
