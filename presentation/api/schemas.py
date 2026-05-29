from pydantic import BaseModel
from decimal import Decimal

from domain.value_objects import Currency


class CreatePaymentRequest(BaseModel):
    amount: Decimal
    currency: Currency
    description: str
    metadata: dict = {}
    webhook_url: str


class PaymentResponse(BaseModel):
    id: str
    status: str
    created_at: str
