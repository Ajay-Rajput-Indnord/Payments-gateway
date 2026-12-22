"""ORM models for captures (read model) and refunds.

All monetary fields are stored as integers in minor currency units
(e.g. cents) — never as floating point — so comparisons and sums are exact.
"""

import uuid
from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base
from app.enums import ReasonCode, RefundStatus


def _uuid() -> str:
    """Generate a string primary key for new rows."""
    return str(uuid.uuid4())


class Capture(Base):
    """A captured card payment that refunds may be raised against.

    Card capture is owned by the settlement slice and is out of scope here;
    this table is the local read model the refund API validates against.
    """

    __tablename__ = "captures"

    id: Mapped[str] = mapped_column(String, primary_key=True, default=_uuid)
    amount_minor: Mapped[int] = mapped_column(Integer, nullable=False)
    currency: Mapped[str] = mapped_column(String(3), nullable=False)
    captured_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)

    refunds: Mapped[list["Refund"]] = relationship(back_populates="capture")


class Refund(Base):
    """A refund request raised against a capture."""

    __tablename__ = "refunds"

    id: Mapped[str] = mapped_column(String, primary_key=True, default=_uuid)
    capture_id: Mapped[str] = mapped_column(ForeignKey("captures.id"), nullable=False)
    amount_minor: Mapped[int] = mapped_column(Integer, nullable=False)
    currency: Mapped[str] = mapped_column(String(3), nullable=False)
    reason_code: Mapped[ReasonCode] = mapped_column(String, nullable=False)
    note: Mapped[str | None] = mapped_column(String, nullable=True)
    status: Mapped[RefundStatus] = mapped_column(String, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)

    capture: Mapped[Capture] = relationship(back_populates="refunds")
