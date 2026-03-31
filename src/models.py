"""
Pydantic models for the E-commerce Data API.
"""

from __future__ import annotations

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


# ---------------------------------------------------------------------------
# Product models
# ---------------------------------------------------------------------------

class PricePoint(BaseModel):
    date: str = Field(..., description="ISO 8601 date string (YYYY-MM-DD)")
    price: float = Field(..., ge=0, description="Price in USD")
    currency: str = Field(default="USD")


class InventoryLevel(BaseModel):
    product_id: str
    sku: str
    in_stock: bool
    quantity: int = Field(..., ge=0)
    warehouse_location: str
    last_updated: str = Field(..., description="ISO 8601 datetime")
    reserved: int = Field(default=0, ge=0)
    available: int = Field(..., ge=0)


class Product(BaseModel):
    id: str
    name: str
    brand: str
    category: str
    subcategory: str
    sku: str
    description: str
    current_price: float = Field(..., ge=0)
    original_price: float = Field(..., ge=0)
    currency: str = Field(default="USD")
    rating: float = Field(..., ge=0, le=5)
    review_count: int = Field(..., ge=0)
    in_stock: bool
    quantity: int = Field(..., ge=0)
    image_url: str
    product_url: str
    tags: list[str] = Field(default_factory=list)
    attributes: dict = Field(default_factory=dict)
    created_at: str
    updated_at: str


class ProductSummary(BaseModel):
    """Lightweight product summary used in search results and trending."""
    id: str
    name: str
    brand: str
    category: str
    current_price: float
    original_price: float
    currency: str = "USD"
    rating: float
    review_count: int
    in_stock: bool
    image_url: str
    product_url: str


class PriceResponse(BaseModel):
    product_id: str
    name: str
    current_price: float
    original_price: float
    currency: str = "USD"
    discount_percent: float
    in_stock: bool
    last_updated: str


class PriceHistoryResponse(BaseModel):
    product_id: str
    name: str
    currency: str = "USD"
    history: list[PricePoint]
    min_price: float
    max_price: float
    avg_price: float
    price_trend: str = Field(..., description="'rising', 'falling', or 'stable'")


class CompareResponse(BaseModel):
    products: list[Product]
    best_price: str = Field(..., description="Product ID with the best (lowest) price")
    best_rated: str = Field(..., description="Product ID with the highest rating")
    best_value: str = Field(..., description="Product ID with best rating-to-price ratio")


# ---------------------------------------------------------------------------
# Category models
# ---------------------------------------------------------------------------

class CategorySummary(BaseModel):
    name: str
    slug: str
    product_count: int
    subcategories: list[str]


class CategoriesResponse(BaseModel):
    categories: list[CategorySummary]
    total: int


# ---------------------------------------------------------------------------
# Search models
# ---------------------------------------------------------------------------

class SearchResponse(BaseModel):
    query: str
    category: Optional[str]
    results: list[ProductSummary]
    total: int
    page: int
    limit: int


# ---------------------------------------------------------------------------
# Trending models
# ---------------------------------------------------------------------------

class TrendingProduct(BaseModel):
    rank: int
    product: ProductSummary
    trend_score: float = Field(..., ge=0, le=100)
    price_change_7d: float = Field(..., description="Percentage price change over 7 days")
    views_7d: int


class TrendingResponse(BaseModel):
    products: list[TrendingProduct]
    generated_at: str


# ---------------------------------------------------------------------------
# API / payment models
# ---------------------------------------------------------------------------

class PaymentRequired(BaseModel):
    error: str = "payment_required"
    message: str
    endpoint: str
    cost_usd: float
    billing_url: str = "https://api.mainlayer.xyz/billing"


class ErrorResponse(BaseModel):
    error: str
    message: str
    details: Optional[str] = None


class HealthResponse(BaseModel):
    status: str = "ok"
    version: str
    timestamp: str
