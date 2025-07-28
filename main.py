from fastapi import FastAPI, Depends
from routers import signals, orders
from db import create_db_and_tables

app = FastAPI()

@app.on_event("startup")
def on_startup():
    create_db_and_tables()

app.include_router(signals.router, prefix="/signals")
app.include_router(orders.router, prefix="/orders")

@app.get("/ping")
def ping():
    return {"status": "ok"}
