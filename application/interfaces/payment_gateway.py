from typing import Protocol
from uuid import UUID


class PaymentGateway(Protocol):
    async def process(self, payment_id: UUID) -> bool:
        ...
