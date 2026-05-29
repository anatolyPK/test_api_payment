from typing import Protocol, Optional
from uuid import UUID

from domain.entities import Payment


class PaymentRepository(Protocol):
    async def add(self, payment: Payment) -> None:
        ...

    async def get_by_id(self, payment_id: UUID) -> Optional[Payment]:
        ...

    async def get_by_idempotency_key(self, key: str) -> Optional[Payment]:
        ...

    async def update(self, payment: Payment) -> None:
        ...
