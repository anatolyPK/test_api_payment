from application.use_cases.create_payment import CreatePaymentUseCase
from application.use_cases.get_payment import GetPaymentUseCase

from infrastructure.db.uow.sqlalchemy_uow import SqlAlchemyUnitOfWork


def get_uow():
    return SqlAlchemyUnitOfWork()


def get_create_payment_use_case():
    return CreatePaymentUseCase(uow=get_uow())


def get_get_payment_use_case():
    return GetPaymentUseCase(uow=get_uow())

