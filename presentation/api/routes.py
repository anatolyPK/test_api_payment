from fastapi import APIRouter, Depends, Header, HTTPException

from application.commands import CreatePaymentCommand
from application.use_cases.create_payment import CreatePaymentUseCase
from application.use_cases.get_payment import GetPaymentUseCase

from presentation.api.schemas import (
    CreatePaymentRequest,
    PaymentResponse,
)
from presentation.api.dependencies import (
    get_create_payment_use_case,
    get_get_payment_use_case,
)

router = APIRouter()


@router.post("/payments", status_code=202)
async def create_payment(
    request: CreatePaymentRequest,
    idempotency_key: str = Header(..., alias="Idempotency-Key"),
    use_case: CreatePaymentUseCase = Depends(get_create_payment_use_case),
):
    cmd = CreatePaymentCommand(
        amount=request.amount,
        currency=request.currency,
        description=request.description,
        metadata=request.metadata,
        idempotency_key=idempotency_key,
        webhook_url=request.webhook_url,
    )

    payment = await use_case.execute(cmd)

    return PaymentResponse(
        id=str(payment.id),
        status=payment.status.value,
        created_at=payment.created_at.isoformat(),
    )


@router.get("/payments/{payment_id}")
async def get_payment(
    payment_id: str,
    use_case: GetPaymentUseCase = Depends(get_get_payment_use_case),
):
    payment = await use_case.execute(payment_id)

    if not payment:
        raise HTTPException(status_code=404)

    return payment

