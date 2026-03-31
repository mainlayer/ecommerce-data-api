# ecommerce-data-api

E-commerce product catalog, price tracking, and inventory data sold to AI shopping agents per query via [Mainlayer](https://mainlayer.fr).

## Overview

Aggregated product data across major retailers: catalogs, 90-day price history, real-time inventory, and trend analysis. Pay-per-query for price intelligence.

**API Docs:** https://ecommerce-data-api.example.com/docs

## Pricing

- `/products` — $0.01 per query
- `/products/{id}/price-history` — $0.02 per product
- `/inventory` — $0.01 per query
- `/health` — FREE

Supported categories: electronics, clothing, home, books, sports, toys, beauty, food, automotive, furniture

## Agent Example: Price & Inventory Intelligence

```python
from mainlayer import MainlayerClient
import httpx

client = MainlayerClient(api_key="sk_test_...")
token = client.get_access_token("ecommerce-data-api")

# Search products ($0.01)
products = httpx.get(
    "https://ecommerce-data-api.example.com/products",
    params={"category": "electronics", "min_price": 100, "max_price": 500},
    headers={"X-Mainlayer-Token": token}
).json()

# Get price history for best match ($0.02)
history = httpx.get(
    f"https://ecommerce-data-api.example.com/products/{products[0]['id']}/price-history",
    headers={"X-Mainlayer-Token": token}
).json()
print(f"Price trend: {history['trend']}")
```

## Endpoints

| Method | Path | Cost | Description |
|--------|------|------|-------------|
| `GET` | `/products` | $0.01 | Search catalog (filter: `category`, `brand`, `price_min`, `price_max`, `in_stock`) |
| `GET` | `/products/{id}/price-history` | $0.02 | 90-day price history + trend (up/down/stable) |
| `GET` | `/inventory` | $0.01 | Real-time inventory levels by retailer |
| `GET` | `/health` | FREE | Health check |

## Install & Run

```bash
pip install mainlayer httpx
pip install -e ".[dev]"
uvicorn src.main:app --reload
pytest tests/
```

## Environment Variables

```
MAINLAYER_API_KEY      # Your Mainlayer API key
MAINLAYER_RESOURCE_ID  # Resource ID from dashboard
```

📚 [Mainlayer Docs](https://docs.mainlayer.fr) | [mainlayer.fr](https://mainlayer.fr)
