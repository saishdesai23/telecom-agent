"""Chat endpoint — accepts a user message and streams agent responses."""
from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.ext.asyncio import AsyncSession
from db.session import get_db

router = APIRouter()


class ChatRequest(BaseModel):
    customer_id: str
    thread_id: str
    message: str


class ChatResponse(BaseModel):
    thread_id: str
    response: str
    resolved: bool


@router.post("/", response_model=ChatResponse)
async def chat(body: ChatRequest, db: AsyncSession = Depends(get_db)):
    raise NotImplementedError
