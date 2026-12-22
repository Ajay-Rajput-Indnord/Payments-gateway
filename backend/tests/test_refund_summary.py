"""Tests for GET /captures/{captureId}/refund-summary."""


def test_summary_reports_capture_details_and_full_balance(client, make_capture):
    """A fresh capture with no refunds reports its full amount as refundable."""
    capture = make_capture(amount_minor=10_000, currency="GBP")

    response = client.get(f"/captures/{capture.id}/refund-summary")

    assert response.status_code == 200
    body = response.json()
    assert body["captured_amount_minor"] == 10_000
    assert body["currency"] == "GBP"
    assert body["refundable_balance_minor"] == 10_000
    assert isinstance(body["captured_amount_minor"], int)
    assert isinstance(body["refundable_balance_minor"], int)


def test_summary_404_for_unknown_capture(client, db_session):
    """An unknown capture id returns 404, not a crash or default balance."""
    response = client.get("/captures/does-not-exist/refund-summary")

    assert response.status_code == 404
