from dataclasses import dataclass
from uuid import UUID
from datetime import datetime

from domain.value_objects import PaymentStatus


@dataclass(frozen=True)
class Event:
    occurred_at: datetime


@dataclass(frozen=True)
class PaymentCreated(Event):
    payment_id: UUID


@dataclass(frozen=True)
class PaymentProcessed(Event):
    payment_id: UUID
    status: PaymentStatus
