"""FastAPI application entrypoint for the refund request API."""

from fastapi import FastAPI

from app.database import Base, engine
from app.routers.refunds import router as refunds_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Payments Gateway — Refund Request API")
app.include_router(refunds_router)
