from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Serwis Produktów")


class Product(BaseModel):
    id: int
    name: str
    price: float


PRODUCTS_DB: dict[int, Product] = {
    123: Product(id=123, name="Laptop", price=4500.00),
    124: Product(id=124, name="Mysz bezprzewodowa", price=120.00),
    125: Product(id=125, name="Monitor 27\"", price=1350.00),
}


@app.get("/products/{product_id}", response_model=Product)
def get_product(product_id: int) -> Product:
    product = PRODUCTS_DB.get(product_id)
    if product is None:
        raise HTTPException(
            status_code=404,
            detail=f"Produkt o ID {product_id} nie istnieje.",
        )
    return product
