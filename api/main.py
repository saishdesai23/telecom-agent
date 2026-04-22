"""FastAPI application entrypoint."""
from fastapi import FastAPI
from api.routers import chat, customers, tickets, health

app = FastAPI(title="Telecom Support Agent", version="0.1.0")

app.include_router(health.router)
app.include_router(chat.router, prefix="/chat", tags=["chat"])
app.include_router(customers.router, prefix="/customers", tags=["customers"])
app.include_router(tickets.router, prefix="/tickets", tags=["tickets"])
