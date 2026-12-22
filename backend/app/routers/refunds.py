"""Routes for raising refunds and reading a capture's refund summary."""

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas import RefundCreateRequest, RefundResponse, RefundSummaryResponse
from app.services.refund_service import (
    CaptureNotFoundError,
    RefundValidationError,
    create_refund,
    get_capture_or_raise,
    refundable_balance_minor,
)

router = APIRouter(tags=["refunds"])

DbSession = Annotated[Session, Depends(get_db)]


@router.get("/captures/{capture_id}/refund-summary", response_model=RefundSummaryResponse)
def get_refund_summary(capture_id: str, db: DbSession) -> RefundSummaryResponse:
    """Return the capture's amount, currency, capture date and refundable balance."""
    try:
        capture = get_capture_or_raise(db, capture_id)
    except CaptureNotFoundError as exc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="capture not found"
        ) from exc

    return RefundSummaryResponse(
        capture_id=capture.id,
        captured_amount_minor=capture.amount_minor,
        currency=capture.currency,
        captured_at=capture.captured_at,
        refundable_balance_minor=refundable_balance_minor(db, capture),
    )


@router.post("/refunds", response_model=RefundResponse, status_code=status.HTTP_201_CREATED)
def post_refund(request: RefundCreateRequest, db: DbSession) -> RefundResponse:
    """Validate and create a refund request against an existing capture."""
    try:
        refund = create_refund(db, request)
    except CaptureNotFoundError as exc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="capture not found"
        ) from exc
    except RefundValidationError as exc:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT, detail=str(exc)
        ) from exc
    return refund
