"""The auto-approve threshold is configurable, not hard-coded."""

from app.config import settings


def test_auto_approve_threshold_is_configurable(client, make_capture):
    """Lowering the threshold at runtime changes which refunds auto-approve."""
    capture = make_capture(amount_minor=10_000, currency="GBP")
    original = settings.auto_approve_threshold_minor_units
    try:
        settings.auto_approve_threshold_minor_units = 1_000

        response = client.post(
            "/refunds",
            json={
                "capture_id": capture.id,
                "amount_minor": 2_000,
                "currency": "GBP",
                "reason_code": "customer_request",
            },
        )

        assert response.status_code == 201
        assert response.json()["status"] == "pending_approval"
    finally:
        settings.auto_approve_threshold_minor_units = original


def test_default_threshold_is_fifty_units_of_currency(monkeypatch):
    """The documented default is 50.00, i.e. 5000 minor units."""
    from app.config import Settings

    monkeypatch.delenv("REFUND_API_AUTO_APPROVE_THRESHOLD_MINOR_UNITS", raising=False)
    assert Settings().auto_approve_threshold_minor_units == 5_000
