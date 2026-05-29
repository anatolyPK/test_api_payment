from application.commands import CreatePaymentCommand
from application.dto import PaymentDTO
from application.interfaces.unit_of_work import UnitOfWork

from domain.entities import Payment


class CreatePaymentUseCase:
    def __init__(self, uow: UnitOfWork):
        self.uow = uow

    async def execute(self, cmd: CreatePaymentCommand) -> PaymentDTO:
        async with self.uow:
            existing = await self.uow.payments.get_by_idempotency_key(
                cmd.idempotency_key
            )
            if existing:
                return self._to_dto(existing)

            payment = Payment.create(
                amount=cmd.amount,
                currency=cmd.currency,
                description=cmd.description,
                metadata=cmd.metadata,
                idempotency_key=cmd.idempotency_key,
                webhook_url=cmd.webhook_url,
            )

            await self.uow.payments.add(payment)

            for event in payment.pull_events():
                self.uow.collect_event(event)

            await self.uow.commit()

            return self._to_dto(payment)

    def _to_dto(self, payment: Payment) -> PaymentDTO:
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
