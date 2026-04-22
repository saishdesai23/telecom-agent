"""Seed the database with sample customers for development."""
import asyncio
import uuid
from db.session import AsyncSessionLocal
from db.models.customer import Customer


async def seed():
    async with AsyncSessionLocal() as session:
        customers = [
            Customer(id=str(uuid.uuid4()), name="Alice Smith", email="alice@example.com",
                     phone="555-0101", plan="premium"),
            Customer(id=str(uuid.uuid4()), name="Bob Jones", email="bob@example.com",
                     phone="555-0102", plan="basic"),
        ]
        session.add_all(customers)
        await session.commit()
    print(f"Seeded {len(customers)} customers.")


if __name__ == "__main__":
    asyncio.run(seed())
