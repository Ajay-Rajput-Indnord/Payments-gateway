"""Fixed-list enumerations shared across the refund request API."""

from enum import StrEnum


class ReasonCode(StrEnum):
    """Allowed reason codes for a refund request."""

    CUSTOMER_REQUEST = "customer_request"
    DUPLICATE = "duplicate"
    FRAUD = "fraud"
    GOODS_NOT_RECEIVED = "goods_not_received"
    OTHER = "other"


class RefundStatus(StrEnum):
    """Lifecycle states a refund can be in.

    Only ``approved`` and ``pending_approval`` are ever set by the refund
    request API; the remaining values are reserved for later slices
    (approval, execution) so the column does not need to change shape then.
    """

    PENDING_APPROVAL = "pending_approval"
    APPROVED = "approved"
    EXECUTED = "executed"
    FAILED = "failed"
    REJECTED = "rejected"


BALANCE_EXCLUDED_STATUSES = frozenset({RefundStatus.REJECTED, RefundStatus.FAILED})
