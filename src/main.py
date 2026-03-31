"""
E-commerce Data API

Product catalog, price history, and inventory data sold to AI agents per query via Mainlayer.
"""

from __future__ import annotations

import os
from datetime import datetime
from typing import Optional

from fastapi import FastAPI, Depends, HTTPException, Header, Query
from mainlayer import MainlayerClient

from .products_db import (
    get_all_products,
    get_product,
    get_price_history,
    get_inventory,
    get_trending,
    get_categories,
)
from .models import HealthResponse

app = FastAPI(
    title="E-commerce Data API",
    description="Product catalog, price tracking, and inventory data for AI agents — billed per query via Mainlayer.",
    version="1.0.0",
)

ml = MainlayerClient(api_key=os.environ.get("MAINLAYER_API_KEY", ""))
RESOURCE_ID = os.environ.get("MAINLAYER_RESOURCE_ID", "")


async def require_payment(x_mainlayer_token: str = Header(...)):
    access = await ml.resources.verify_access(RESOURCE_ID, x_mainlayer_token)
    if not access.authorized:
        raise HTTPException(
            status_code=402,
            detail={
                "error": "payment_required",
                "message": "This endpoint is billed per query. Get access at mainlayer.fr",
                "payment_url": "https://mainlayer.fr",
            },
        )
    return access


@app.get("/products")
async def list_products(
    category: Optional[str] = Query(None, description="Filter by category (e.g. electronics, clothing)"),
    brand: Optional[str] = Query(None, description="Filter by brand name"),
    in_stock: Optional[bool] = Query(None, description="Filter by stock availability"),
    min_price: Optional[float] = Query(None, description="Minimum price (USD)"),
    max_price: Optional[float] = Query(None, description="Maximum price (USD)"),
    page: int = Query(1, ge=1),
    limit: int = Query(20, ge=1, le=100),
    _access=Depends(require_payment),
):
    """List products with optional filters. Returns lightweight summaries."""
    all_prods = get_all_products()

    if category:
        all_prods = [p for p in all_prods if p.category.lower() == category.lower()]
    if brand:
        all_prods = [p for p in all_prods if brand.lower() in p.brand.lower()]
    if in_stock is not None:
        all_prods = [p for p in all_prods if p.in_stock == in_stock]
    if min_price is not None:
        all_prods = [p for p in all_prods if p.current_price >= min_price]
    if max_price is not None:
        all_prods = [p for p in all_prods if p.current_price <= max_price]

    total = len(all_prods)
    start = (page - 1) * limit
    page_prods = all_prods[start : start + limit]

    return {
        "total": total,
        "page": page,
        "limit": limit,
        "results": [p.model_dump() for p in page_prods],
    }


@app.get("/products/{product_id}/price-history")
async def get_product_price_history(
    product_id: str,
    _access=Depends(require_payment),
):
    """
    Get 90-day price history for a product.
    Includes min/max/avg prices and trend direction.
    """
    history = get_price_history(product_id)
    if history is None:
        raise HTTPException(status_code=404, detail=f"Product '{product_id}' not found")
    return history


@app.get("/inventory")
async def list_inventory(
    category: Optional[str] = Query(None),
    in_stock: Optional[bool] = Query(None),
    page: int = Query(1, ge=1),
    limit: int = Query(20, ge=1, le=100),
    _access=Depends(require_payment),
):
    """
    Get real-time inventory levels for products.
    Includes quantity, reservation count, and warehouse location.
    """
    all_prods = get_all_products()

    inv_items = []
    for prod in all_prods:
        item = get_inventory(prod.id)
        if item is None:
            continue
        if category and prod.category.lower() != category.lower():
            continue
        if in_stock is not None and item.in_stock != in_stock:
            continue
        inv_items.append(item)

    total = len(inv_items)
    start = (page - 1) * limit
    page_items = inv_items[start : start + limit]

    return {
        "total": total,
        "page": page,
        "limit": limit,
        "inventory": [i.model_dump() for i in page_items],
    }


@app.get("/health")
async def health():
    return HealthResponse(
        status="ok",
        version="1.0.0",
        timestamp=datetime.utcnow().isoformat(),
    )
