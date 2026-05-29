from dataclasses import dataclass
from decimal import Decimal
from typing import Dict

from domain.value_objects import Currency


@dataclass(slots=True)
class CreatePaymentCommand:
    amount: Decimal
    currency: Currency
    description: str
    metadata: Dict
    idempotency_key: str
    webhook_url: str
