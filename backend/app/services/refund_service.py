"""Validation and creation logic for refund requests."""

from datetime import UTC, datetime

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.config import settings
from app.enums import BALANCE_EXCLUDED_STATUSES, ReasonCode, RefundStatus
from app.models import Capture, Refund
from app.schemas import RefundCreateRequest


class RefundValidationError(Exception):
    """Raised when a refund request fails a business validation rule."""


class CaptureNotFoundError(Exception):
    """Raised when the referenced capture does not exist."""


def get_capture_or_raise(db: Session, capture_id: str) -> Capture:
    """Fetch a capture by id, raising CaptureNotFoundError if missing."""
    capture = db.get(Capture, capture_id)
    if capture is None:
        raise CaptureNotFoundError(f"capture {capture_id} not found")
    return capture


def refundable_balance_minor(db: Session, capture: Capture) -> int:
    """Compute the capture's refundable balance in integer minor units.

    Refunds that are rejected or failed never held funds (failed restores
    the balance on decline), so only the remaining statuses are subtracted.
    """
    reserved = db.scalar(
        select(func.coalesce(func.sum(Refund.amount_minor), 0)).where(
            Refund.capture_id == capture.id,
            Refund.status.notin_(BALANCE_EXCLUDED_STATUSES),
        )
    )
    return capture.amount_minor - int(reserved or 0)


def _capture_age_days(capture: Capture) -> int:
    """Return the whole number of days since the capture was taken."""
    now = datetime.now(UTC)
    captured_at = capture.captured_at
    if captured_at.tzinfo is None:
        captured_at = captured_at.replace(tzinfo=UTC)
    return (now - captured_at).days


def create_refund(db: Session, request: RefundCreateRequest) -> Refund:
    """Validate a refund request against business rules and persist it.

    Raises CaptureNotFoundError or RefundValidationError on any rule
    violation; no refund row is created in that case.
    """
    capture = get_capture_or_raise(db, request.capture_id)

    if request.currency != capture.currency:
        raise RefundValidationError(
            f"currency {request.currency} does not match capture currency {capture.currency}"
        )

    if _capture_age_days(capture) > settings.max_capture_age_days:
        raise RefundValidationError(
            f"capture is older than {settings.max_capture_age_days} days "
            "and can no longer be refunded"
        )

    balance = refundable_balance_minor(db, capture)
    if request.amount_minor > balance:
        raise RefundValidationError(
            f"refund amount {request.amount_minor} exceeds refundable balance {balance}"
        )

    if request.reason_code == ReasonCode.OTHER and not (request.note and request.note.strip()):
        raise RefundValidationError("note is required when reason_code is 'other'")

    status = (
        RefundStatus.APPROVED
        if request.amount_minor <= settings.auto_approve_threshold_minor_units
        else RefundStatus.PENDING_APPROVAL
    )

    refund = Refund(
        capture_id=capture.id,
        amount_minor=request.amount_minor,
        currency=request.currency,
        reason_code=request.reason_code,
        note=request.note,
        status=status,
        created_at=datetime.now(UTC),
    )
    db.add(refund)
    db.commit()
    db.refresh(refund)
    return refund
