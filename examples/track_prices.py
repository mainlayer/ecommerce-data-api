"""
Example: AI agent tracking product prices and checking inventory.

Usage:
    MAINLAYER_TOKEN=your-token python examples/track_prices.py
"""

import os
import httpx

BASE_URL = os.environ.get("ECOMMERCE_API_URL", "http://localhost:8000")
TOKEN = os.environ.get("MAINLAYER_TOKEN", "your-mainlayer-token-here")

HEADERS = {"X-Mainlayer-Token": TOKEN}


def list_products(category: str | None = None, in_stock: bool | None = None):
    params = {"limit": 5}
    if category:
        params["category"] = category
    if in_stock is not None:
        params["in_stock"] = str(in_stock).lower()

    resp = httpx.get(f"{BASE_URL}/products", headers=HEADERS, params=params)

    if resp.status_code == 402:
        print("Payment required:", resp.json()["detail"]["message"])
        return []

    resp.raise_for_status()
    data = resp.json()
    print(f"Products ({data.get('total', '?')} total):")
    for p in data.get("results", data.get("products", []))[:5]:
        stock = "IN STOCK" if p["in_stock"] else "OUT OF STOCK"
        print(f"  [{p['id']}] {p['name']} — ${p['current_price']:.2f}  {stock}")
    return data.get("results", [])


def track_price_history(product_id: str):
    resp = httpx.get(f"{BASE_URL}/products/{product_id}/price-history", headers=HEADERS)

    if resp.status_code == 402:
        print("Payment required:", resp.json()["detail"]["message"])
        return
    if resp.status_code == 404:
        print(f"Product {product_id} not found")
        return

    resp.raise_for_status()
    data = resp.json()
    print(f"\nPrice history for {data['name']}:")
    print(f"  Current: ${data['current_price']:.2f}")
    print(f"  Min (90d): ${data['min_price']:.2f}  |  Max: ${data['max_price']:.2f}  |  Avg: ${data['avg_price']:.2f}")
    print(f"  Trend: {data['price_trend']}")
    if data["history"]:
        print(f"  Last entry: {data['history'][-1]['date']} → ${data['history'][-1]['price']:.2f}")


def check_inventory(category: str | None = None):
    params = {"limit": 5}
    if category:
        params["category"] = category

    resp = httpx.get(f"{BASE_URL}/inventory", headers=HEADERS, params=params)

    if resp.status_code == 402:
        print("Payment required:", resp.json()["detail"]["message"])
        return

    resp.raise_for_status()
    data = resp.json()
    print(f"\nInventory snapshot:")
    for item in data.get("inventory", data.get("results", []))[:5]:
        status = "✓" if item["in_stock"] else "✗"
        print(f"  {status} {item['sku']} — qty: {item['quantity']}  available: {item['available']}")


if __name__ == "__main__":
    products = list_products(category="electronics", in_stock=True)
    if products:
        track_price_history(products[0]["id"])
    check_inventory()
