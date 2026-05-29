
from dataclasses import dataclass, field
from datetime import datetime
from decimal import Decimal
from typing import Optional, Dict, List
from uuid import UUID, uuid4

from domain.value_objects import Currency
from domain.value_objects import PaymentStatus
from domain.events import PaymentCreated, PaymentProcessed, Event
from domain.exceptions import InvalidStatusTransition


@dataclass
class Payment:
    id: UUID
    amount: Decimal
    currency: Currency
    description: str
    metadata: dict
    idempotency_key: str
    webhook_url: str

    status: PaymentStatus = PaymentStatus.PENDING
    created_at: datetime = field(default_factory=lambda: datetime.now())
    processed_at: Optional[datetime] = None

    _events: List[Event] = field(default_factory=list, init=False, repr=False)

    @classmethod
    def create(
        cls,
        amount: Decimal,
        currency: Currency,
        description: str,
        metadata: dict,
        idempotency_key: str,
        webhook_url: str,
    ) -> "Payment":
        payment = cls(
            id=uuid4(),
            amount=amount,
            currency=currency,
            description=description,
            metadata=metadata,
            idempotency_key=idempotency_key,
            webhook_url=webhook_url,
        )

        payment._add_event(
            PaymentCreated(
                payment_id=payment.id,
                occurred_at=datetime.now(),
            )
        )

        return payment

    def mark_succeeded(self):
        if self.status != PaymentStatus.PENDING:
            raise InvalidStatusTransition(
                f"Cannot mark succeeded from {self.status}"
            )

        self.status = PaymentStatus.SUCCEEDED
        self.processed_at = datetime.now()

        self._add_event(
            PaymentProcessed(
                payment_id=self.id,
                status=self.status,
                occurred_at=self.processed_at,
            )
        )

    def mark_failed(self):
        if self.status != PaymentStatus.PENDING:
            raise InvalidStatusTransition(
                f"Cannot mark failed from {self.status}"
            )

        self.status = PaymentStatus.FAILED
        self.processed_at = datetime.now()

        self._add_event(
            PaymentProcessed(
                payment_id=self.id,
                status=self.status,
                occurred_at=self.processed_at,
            )
        )

    def _add_event(self, event: Event):
        self._events.append(event)

    def pull_events(self) -> List[Event]:
        events = self._events[:]
        self._events.clear()
        return events
