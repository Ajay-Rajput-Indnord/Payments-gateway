"""Latency check: both endpoints must answer within target under load."""

import time


def test_endpoints_meet_the_latency_target(client, make_capture):
    """95% of 100 consecutive calls to each endpoint return within 300ms."""
    capture = make_capture(amount_minor=1_000_000, currency="GBP")

    summary_durations = []
    for _ in range(100):
        start = time.perf_counter()
        response = client.get(f"/captures/{capture.id}/refund-summary")
        summary_durations.append(time.perf_counter() - start)
        assert response.status_code == 200

    refund_durations = []
    for _ in range(100):
        start = time.perf_counter()
        response = client.post(
            "/refunds",
            json={
                "capture_id": capture.id,
                "amount_minor": 1,
                "currency": "GBP",
                "reason_code": "customer_request",
            },
        )
        refund_durations.append(time.perf_counter() - start)
        assert response.status_code == 201

    for durations in (summary_durations, refund_durations):
        durations.sort()
        p95 = durations[int(len(durations) * 0.95) - 1]
        assert p95 < 0.3
