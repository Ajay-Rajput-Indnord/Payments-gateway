"""Request and response schemas for the refund request API."""

from datetime import datetime

from pydantic import BaseModel, Field, model_validator

from app.enums import ReasonCode, RefundStatus


class RefundSummaryResponse(BaseModel):
    """Response body for GET /captures/{captureId}/refund-summary."""

    capture_id: str
    captured_amount_minor: int
    currency: str
    captured_at: datetime
    refundable_balance_minor: int


class RefundCreateRequest(BaseModel):
    """Request body for POST /refunds."""

    capture_id: str
    amount_minor: int = Field(gt=0)
    currency: str = Field(min_length=3, max_length=3)
    reason_code: ReasonCode
    note: str | None = None

    @model_validator(mode="after")
    def _note_required_for_other(self) -> "RefundCreateRequest":
        """Enforce that reason code 'other' always carries a free-text note."""
        if self.reason_code == ReasonCode.OTHER and not (self.note and self.note.strip()):
            raise ValueError("note is required when reason_code is 'other'")
        return self


class RefundResponse(BaseModel):
    """Response body describing a created refund."""

    id: str
    capture_id: str
    amount_minor: int
    currency: str
    reason_code: ReasonCode
    note: str | None
    status: RefundStatus
    created_at: datetime
