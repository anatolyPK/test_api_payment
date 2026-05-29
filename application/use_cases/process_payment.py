from uuid import UUID

from application.interfaces.unit_of_work import UnitOfWork
from application.interfaces.payment_gateway import PaymentGateway
from application.interfaces.webhook_sender import WebhookSender
from domain.value_objects import PaymentStatus


class ProcessPaymentUseCase:
    def __init__(
        self,
        uow: UnitOfWork,
        gateway: PaymentGateway,
        webhook_sender: WebhookSender,
    ):
        self.uow = uow
        self.gateway = gateway
        self.webhook_sender = webhook_sender

    async def execute(self, payment_id: UUID):
        async with self.uow:
            payment = await self.uow.payments.get_by_id(payment_id)
            if not payment:
                return
            if payment.status != PaymentStatus.PENDING:
                return

            success = await self.gateway.process(payment_id)

            if success:
                payment.mark_succeeded()
            else:
                payment.mark_failed()

            await self.uow.payments.update(payment)

            for event in payment.pull_events():
                self.uow.collect_event(event)

            await self.uow.commit()

        try:
            await self.webhook_sender.send(
                payment.webhook_url,
                {
                    "payment_id": str(payment.id),
                    "status": payment.status.value,
                }
            )
        except Exception as e:
            print(f"Webhook failed {e}")

