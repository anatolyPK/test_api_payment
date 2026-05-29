from uuid import UUID

from application.dto import PaymentDTO
from application.interfaces.unit_of_work import UnitOfWork


class GetPaymentUseCase:
    def __init__(self, uow: UnitOfWork):
        self.uow = uow

    async def execute(self, payment_id: str) -> PaymentDTO | None:
        async with self.uow:
            payment = await self.uow.payments.get_by_id(UUID(payment_id))

            if not payment:
                return None

            return self._to_dto(payment)

    def _to_dto(self, payment) -> PaymentDTO:
        return PaymentDTO(
            id=payment.id,
            amount=payment.amount,
            currency=payment.currency,
            description=payment.description,
            metadata=payment.metadata,
            status=payment.status,
            webhook_url=payment.webhook_url,
            created_at=payment.created_at,
            processed_at=payment.processed_at,
        )
