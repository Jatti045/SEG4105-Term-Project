"""Smart Inventory Fridge API."""

from fastapi import Depends, FastAPI, Request

import catalog
import inventory
import manager
import readings
import recognition
from auth import current_user

app = FastAPI(title="Smart Inventory Fridge API")

# Sent with every response. nosniff stops browsers guessing a different content
# type; same-origin stops other sites embedding API responses.
SECURITY_HEADERS = {
    "X-Content-Type-Options": "nosniff",
    "Cross-Origin-Resource-Policy": "same-origin",
}


@app.middleware("http")
async def add_security_headers(request: Request, call_next):
    response = await call_next(request)
    response.headers.update(SECURITY_HEADERS)
    return response


app.include_router(manager.router)
app.include_router(readings.router)
app.include_router(catalog.router)
app.include_router(inventory.router)
app.include_router(recognition.router)


@app.get("/api/health")
def health():
    return {"status": "ok"}


@app.get("/api/me")
def me(user: dict = Depends(current_user)):
    return user
