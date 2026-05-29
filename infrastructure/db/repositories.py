from decimal import Decimal
from sqlalchemy import select

from domain.entities import Payment
from domain.repository import PaymentRepository

from domain.value_objects import Currency, PaymentStatus
from infrastructure.db.models import PaymentModel


class SqlAlchemyPaymentRepository(PaymentRepository):
    def __init__(self, session):
        self.session = session

    async def add(self, payment: Payment):
        model = PaymentModel(
            id=payment.id,
            amount=payment.amount,
            currency=payment.currency.value,
            description=payment.description,
            meta_data=payment.metadata,
            status=payment.status.value,
            idempotency_key=payment.idempotency_key,
            webhook_url=payment.webhook_url,
            created_at=payment.created_at,
            processed_at=payment.processed_at,
        )
        self.session.add(model)

    async def get_by_id(self, payment_id):
        result = await self.session.execute(
            select(PaymentModel).where(PaymentModel.id == payment_id)
        )
        model = result.scalar_one_or_none()
        return self._to_entity(model) if model else None

    async def get_by_idempotency_key(self, key: str):
        result = await self.session.execute(
            select(PaymentModel).where(PaymentModel.idempotency_key == key)
        )
        model = result.scalar_one_or_none()
        return self._to_entity(model) if model else None

    async def update(self, payment: Payment):
        result = await self.session.execute(
            select(PaymentModel).where(PaymentModel.id == payment.id)
        )
        model = result.scalar_one()

        model.status = payment.status.value
        model.processed_at = payment.processed_at

    def _to_entity(self, model: PaymentModel) -> Payment:
        return Payment(
            id=model.id,
            amount=Decimal(model.amount),
            currency=Currency(model.currency),
            description=model.description,
            metadata=model.meta_data or {},
            status=PaymentStatus(model.status),
            idempotency_key=model.idempotency_key,
            webhook_url=model.webhook_url,
            created_at=model.created_at,
            processed_at=model.processed_at,
        )

