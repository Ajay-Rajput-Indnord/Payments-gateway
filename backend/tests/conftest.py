"""Shared pytest fixtures: an isolated in-memory database per test."""

from datetime import UTC, datetime, timedelta

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.database import Base, get_db
from app.main import app
from app.models import Capture


@pytest.fixture()
def db_session():
    """Provide a fresh in-memory SQLite session and wire it into the app."""
    engine = create_engine(
        "sqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    TestingSessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
    Base.metadata.create_all(bind=engine)

    def override_get_db():
        session = TestingSessionLocal()
        try:
            yield session
        finally:
            session.close()

    app.dependency_overrides[get_db] = override_get_db
    session = TestingSessionLocal()
    try:
        yield session
    finally:
        session.close()
        app.dependency_overrides.clear()


@pytest.fixture()
def client(db_session):
    """A TestClient wired to the isolated database fixture."""
    return TestClient(app)


@pytest.fixture()
def make_capture(db_session):
    """Factory fixture creating a Capture row with sensible defaults."""

    def _make(
        amount_minor: int = 10_000,
        currency: str = "GBP",
        captured_at: datetime | None = None,
    ) -> Capture:
        capture = Capture(
            amount_minor=amount_minor,
            currency=currency,
            captured_at=captured_at or (datetime.now(UTC) - timedelta(days=1)),
        )
        db_session.add(capture)
        db_session.commit()
        db_session.refresh(capture)
        return capture

    return _make
