import asyncio
import random
from uuid import UUID


class FakePaymentGateway:
    async def process(self, payment_id: UUID) -> bool:
        await asyncio.sleep(random.uniform(2, 5))
        return random.random() < 0.9

