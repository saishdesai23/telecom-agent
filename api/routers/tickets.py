"""Support ticket endpoints."""
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from db.session import get_db
from db.repositories.ticket_repo import TicketRepository

router = APIRouter()


@router.get("/{customer_id}")
async def list_tickets(customer_id: str, db: AsyncSession = Depends(get_db)):
    repo = TicketRepository(db)
    return await repo.list_by_customer(customer_id)
