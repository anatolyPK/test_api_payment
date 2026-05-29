import asyncio
from sqlalchemy import select

from infrastructure.db.session import SessionFactory
from infrastructure.db.models import OutboxModel


class OutboxPublisher:
    def __init__(self, publisher):
        self.publisher = publisher

    async def run(self):
        while True:
            async with SessionFactory() as session:
                result = await session.execute(
                    select(OutboxModel).where(OutboxModel.status == "pending")
                )
                events = result.scalars().all()

                for event in events:
                    try:
                        await self.publisher.publish(
                            event.event_type,
                            event.payload,
                        )
                        event.status = "sent"
                    except Exception:
                        event.status = "failed"

                await session.commit()

            await asyncio.sleep(1)

