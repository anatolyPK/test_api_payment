from dataclasses import dataclass
from uuid import UUID
from decimal import Decimal
from datetime import datetime
from typing import Dict, Optional

from domain.value_objects import PaymentStatus
from domain.value_objects import Currency


@dataclass(slots=True, frozen=True)
class PaymentDTO:
    id: UUID
    amount: Decimal
    currency: Currency
    description: str
    metadata: Dict
    status: PaymentStatus
    webhook_url: str
    created_at: datetime
    processed_at: Optional[datetime]
