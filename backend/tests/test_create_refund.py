"""Tests for POST /refunds covering the task's acceptance scenarios."""

from datetime import UTC, datetime, timedelta


def _refund_payload(capture_id, amount_minor, **overrides):
    payload = {
        "capture_id": capture_id,
        "amount_minor": amount_minor,
        "currency": "GBP",
        "reason_code": "customer_request",
    }
    payload.update(overrides)
    return payload


def test_partial_refund_reduces_refundable_balance(client, make_capture):
    """A 30.00 refund on a 100.00 capture leaves a 70.00 refundable balance."""
    capture = make_capture(amount_minor=10_000, currency="GBP")

    response = client.post("/refunds", json=_refund_payload(capture.id, 3_000))
    assert response.status_code == 201
    assert response.json()["status"] == "approved"

    summary = client.get(f"/captures/{capture.id}/refund-summary")
    assert summary.json()["refundable_balance_minor"] == 7_000


def test_over_balance_request_is_rejected(client, make_capture):
    """A second refund exceeding the remaining balance is rejected."""
    capture = make_capture(amount_minor=10_000, currency="GBP")
    first = client.post("/refunds", json=_refund_payload(capture.id, 3_000))
    assert first.status_code == 201

    second = client.post("/refunds", json=_refund_payload(capture.id, 8_000))

    assert second.status_code == 422
    summary = client.get(f"/captures/{capture.id}/refund-summary")
    assert summary.json()["refundable_balance_minor"] == 7_000


def test_auto_approve_threshold_is_honored(client, make_capture):
    """A refund at or below the default 50.00 threshold is approved immediately."""
    capture = make_capture(amount_minor=10_000, currency="GBP")

    response = client.post("/refunds", json=_refund_payload(capture.id, 4_000))

    assert response.status_code == 201
    assert response.json()["status"] == "approved"


def test_above_threshold_request_waits_for_approval(client, make_capture):
    """A refund above the default 50.00 threshold is created as pending approval."""
    capture = make_capture(amount_minor=10_000, currency="GBP")

    response = client.post("/refunds", json=_refund_payload(capture.id, 6_000))

    assert response.status_code == 201
    assert response.json()["status"] == "pending_approval"


def test_currency_mismatch_is_rejected(client, make_capture):
    """A refund currency that differs from the capture currency is rejected."""
    capture = make_capture(amount_minor=10_000, currency="GBP")

    response = client.post("/refunds", json=_refund_payload(capture.id, 1_000, currency="USD"))

    assert response.status_code == 422


def test_stale_capture_is_rejected(client, make_capture):
    """A refund against a capture older than 180 days is rejected and not created."""
    capture = make_capture(
        amount_minor=10_000,
        currency="GBP",
        captured_at=datetime.now(UTC) - timedelta(days=181),
    )

    response = client.post("/refunds", json=_refund_payload(capture.id, 1_000))

    assert response.status_code == 422
    summary = client.get(f"/captures/{capture.id}/refund-summary")
    assert summary.json()["refundable_balance_minor"] == 10_000


def test_reason_code_other_requires_a_note(client, make_capture):
    """'other' without a free-text note is rejected; with a note it succeeds."""
    capture = make_capture(amount_minor=10_000, currency="GBP")

    missing_note = client.post(
        "/refunds", json=_refund_payload(capture.id, 1_000, reason_code="other")
    )
    assert missing_note.status_code == 422

    with_note = client.post(
        "/refunds",
        json=_refund_payload(capture.id, 1_000, reason_code="other", note="Not as described"),
    )
    assert with_note.status_code == 201


def test_amounts_are_never_floating_point(client, make_capture):
    """Refund-summary and refund-create responses carry integer amount fields."""
    capture = make_capture(amount_minor=12_345, currency="GBP")

    summary = client.get(f"/captures/{capture.id}/refund-summary")
    refund = client.post("/refunds", json=_refund_payload(capture.id, 1_000))

    for value in (
        summary.json()["captured_amount_minor"],
        summary.json()["refundable_balance_minor"],
        refund.json()["amount_minor"],
    ):
        assert isinstance(value, int)
        assert not isinstance(value, float)
