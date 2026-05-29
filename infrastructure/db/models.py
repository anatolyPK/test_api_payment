from dataclasses import asdict
import json
from sqlalchemy import String, Numeric, JSON, DateTime
from sqlalchemy.orm import Mapped, mapped_column
from uuid import UUID, uuid4
from datetime import datetime

from infrastructure.db.base import Base


class PaymentModel(Base):
    __tablename__ = "payments"

    id: Mapped[UUID] = mapped_column(primary_key=True)
    amount: Mapped[float]
    currency: Mapped[str]
    description: Mapped[str]
    meta_data: Mapped[dict] = mapped_column(JSON)

    status: Mapped[str]

    idempotency_key: Mapped[str] = mapped_column(String, unique=True)
    webhook_url: Mapped[str]

    created_at: Mapped[datetime]
    processed_at: Mapped[datetime | None]


class OutboxModel(Base):
    __tablename__ = "outbox"

    id: Mapped[str] = mapped_column(primary_key=True, default=lambda: str(uuid4()))
    event_type: Mapped[str] = mapped_column(String)
    payload: Mapped[dict] = mapped_column(JSON)

    status: Mapped[str] = mapped_column(String, default="pending")
    created_at: Mapped[datetime] = mapped_column(default=datetime.now())

    @classmethod
    def from_event(cls, event):
        payload = json.loads(json.dumps(event.__dict__, default=str))
        return cls(
            event_type=event.__class__.__name__,
            payload=payload,
        )

