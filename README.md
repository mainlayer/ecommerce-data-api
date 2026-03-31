# ecommerce-data-api
![CI](https://github.com/mainlayer/ecommerce-data-api/actions/workflows/ci.yml/badge.svg)

E-commerce product catalog, price history tracking, and inventory levels for AI agents — billed per query via Mainlayer.

## Install

```bash
pip install mainlayer httpx
```

## Quickstart

```python
import httpx

response = httpx.get(
    "https://your-api.com/products",
    headers={"X-Mainlayer-Token": "your-token"},
    params={"category": "electronics", "in_stock": "true"}
)
print(response.json())
```

## Endpoints

| Method | Path | Description |
|--------|------|-------------|
| `GET` | `/products` | List products (filter by category, brand, price, stock) |
| `GET` | `/products/{id}/price-history` | 90-day price history with trend analysis |
| `GET` | `/inventory` | Real-time inventory levels and availability |
| `GET` | `/health` | Health check |

All data endpoints require `X-Mainlayer-Token` header.

## Running locally

```bash
pip install -e ".[dev]"
uvicorn src.main:app --reload
```

## Running tests

```bash
pytest tests/
```

## Environment variables

| Variable | Description |
|----------|-------------|
| `MAINLAYER_API_KEY` | Your Mainlayer API key |
| `MAINLAYER_RESOURCE_ID` | The resource ID for this API |

📚 [mainlayer.fr](https://mainlayer.fr)
