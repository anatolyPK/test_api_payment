from application.use_cases.process_payment import ProcessPaymentUseCase

from infrastructure.db.uow.sqlalchemy_uow import SqlAlchemyUnitOfWork
from infrastructure.external.payment_gateway import FakePaymentGateway
from infrastructure.external.webhook_sender import HttpWebhookSender


class PaymentHandler:
    def __init__(self):
        self.uow = SqlAlchemyUnitOfWork()
        self.gateway = FakePaymentGateway()
        self.webhook = HttpWebhookSender()

        self.use_case = ProcessPaymentUseCase(
            uow=self.uow,
            gateway=self.gateway,
            webhook_sender=self.webhook,
        )

    async def handle(self, message: dict):
        payment_id = message["payment_id"]

        await self.use_case.execute(payment_id)

