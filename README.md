# System rozproszony – Serwis Produktów i Serwis Magazynowy

System składa się z dwóch niezależnych mikroserwisów REST API napisanych w Pythonie (FastAPI):
- **Serwis Produktów** (`localhost:8001`) – udostępnia `GET /products/{id}`
- **Serwis Magazynowy** (`localhost:8002`) – udostępnia `GET /stock/{productId}` i weryfikuje istnienie produktu w Serwisie Produktów

## Instalacja zależności

```bash
pip install fastapi uvicorn httpx
