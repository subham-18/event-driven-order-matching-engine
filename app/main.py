from fastapi import FastAPI
from app.api.order import router

app = FastAPI(
    title="Order Matching Engine",
    version="1.0.0",
)

app.include_router(router)
