from infrastructure.db.session import SessionFactory
from infrastructure.db.repositories import SqlAlchemyPaymentRepository
from infrastructure.db.models import OutboxModel


class SqlAlchemyUnitOfWork:
    def __init__(self):
        self.session_factory = SessionFactory
        self.events = []

    async def __aenter__(self):
        self.session = self.session_factory()
        self.payments = SqlAlchemyPaymentRepository(self.session)
        return self

    async def __aexit__(self, *args):
        await self.session.close()

    def collect_event(self, event):
        self.events.append(event)

    async def commit(self):
        for event in self.events:
            self.session.add(OutboxModel.from_event(event))

        await self.session.commit()
        self.events.clear()

    async def rollback(self):
        await self.session.rollback()
        
