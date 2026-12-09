import os
import httpx
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Serwis Magazynowy")

PRODUCT_SERVICE_URL = os.getenv("PRODUCT_SERVICE_URL", "http://localhost:8001")

STOCK_DB: dict[int, int] = {
    123: 15,
    124: 40,
    125: 0,
}


class StockResponse(BaseModel):
    productId: int
    quantity: int


@app.get("/stock/{product_id}", response_model=StockResponse)
async def get_stock(product_id: int) -> StockResponse:
    product_url = f"{PRODUCT_SERVICE_URL}/products/{product_id}"

    try:
        async with httpx.AsyncClient(timeout=3.0) as client:
            response = await client.get(product_url)
    except httpx.RequestError as exc:
        raise HTTPException(
            status_code=502,
            detail=f"Nie można połączyć się z Serwisem Produktów: {exc}",
        ) from exc

    if response.status_code == 404:
        raise HTTPException(
            status_code=404,
            detail=f"Produkt o ID {product_id} nie istnieje w Serwisie Produktów.",
        )

    if response.status_code != 200:
        raise HTTPException(
            status_code=502,
            detail=f"Nieoczekiwana odpowiedź Serwisu Produktów: HTTP {response.status_code}",
        )

    quantity = STOCK_DB.get(product_id, 0)
    return StockResponse(productId=product_id, quantity=quantity)
