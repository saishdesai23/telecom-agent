"""Data access layer for Ticket records."""
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from db.models.ticket import Ticket


class TicketRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(self, ticket: Ticket) -> Ticket:
        self.session.add(ticket)
        await self.session.commit()
        await self.session.refresh(ticket)
        return ticket

    async def list_by_customer(self, customer_id: str) -> list[Ticket]:
        result = await self.session.execute(
            select(Ticket).where(Ticket.customer_id == customer_id).order_by(Ticket.created_at.desc())
        )
        return list(result.scalars().all())
