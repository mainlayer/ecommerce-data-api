"""
In-memory product database with 100+ realistic products across categories.
Provides price history, inventory data, and trending signals.
"""

from __future__ import annotations

import random
from datetime import datetime, timedelta
from typing import Optional

from .models import (
    InventoryLevel,
    PriceHistoryResponse,
    PricePoint,
    PriceResponse,
    Product,
    ProductSummary,
    TrendingProduct,
)

# ---------------------------------------------------------------------------
# Raw product data
# ---------------------------------------------------------------------------

_RAW_PRODUCTS: list[dict] = [
    # ── Electronics / Laptops ────────────────────────────────────────────────
    {
        "id": "elec-001", "name": "ProBook Ultra 15 Laptop", "brand": "Nexus",
        "category": "electronics", "subcategory": "laptops", "sku": "NX-PBU15-8G",
        "description": "15.6\" FHD display, Intel Core i7, 16 GB RAM, 512 GB SSD.",
        "current_price": 1199.99, "original_price": 1499.99,
        "rating": 4.6, "review_count": 2341, "in_stock": True, "quantity": 48,
        "warehouse_location": "WH-WEST-A",
        "tags": ["laptop", "ultrabook", "work", "intel"],
        "attributes": {"screen_size": "15.6in", "ram": "16GB", "storage": "512GB SSD", "os": "Windows 11"},
        "image_url": "https://cdn.example.com/products/elec-001.jpg",
        "product_url": "https://store.example.com/products/elec-001",
    },
    {
        "id": "elec-002", "name": "SlimAir 13 Laptop", "brand": "Aerotech",
        "category": "electronics", "subcategory": "laptops", "sku": "AT-SA13-M2",
        "description": "Ultra-thin 13\" laptop with M2 chip, 8 GB RAM, 256 GB SSD.",
        "current_price": 899.00, "original_price": 999.00,
        "rating": 4.8, "review_count": 5120, "in_stock": True, "quantity": 122,
        "warehouse_location": "WH-EAST-B",
        "tags": ["laptop", "thin", "lightweight", "m2"],
        "attributes": {"screen_size": "13in", "ram": "8GB", "storage": "256GB SSD", "os": "macOS"},
        "image_url": "https://cdn.example.com/products/elec-002.jpg",
        "product_url": "https://store.example.com/products/elec-002",
    },
    {
        "id": "elec-003", "name": "GamerForce X17 Laptop", "brand": "VortexPC",
        "category": "electronics", "subcategory": "laptops", "sku": "VP-GFX17-RTX",
        "description": "17\" 144 Hz gaming laptop, RTX 4070, 32 GB DDR5, 1 TB NVMe.",
        "current_price": 1849.00, "original_price": 2199.00,
        "rating": 4.5, "review_count": 987, "in_stock": True, "quantity": 31,
        "warehouse_location": "WH-WEST-A",
        "tags": ["gaming", "laptop", "rtx", "high-performance"],
        "attributes": {"screen_size": "17in", "ram": "32GB", "storage": "1TB NVMe", "gpu": "RTX 4070"},
        "image_url": "https://cdn.example.com/products/elec-003.jpg",
        "product_url": "https://store.example.com/products/elec-003",
    },
    # ── Electronics / Phones ─────────────────────────────────────────────────
    {
        "id": "elec-004", "name": "Pixel Pro 12 Smartphone", "brand": "Lumex",
        "category": "electronics", "subcategory": "smartphones", "sku": "LX-PP12-256",
        "description": "6.7\" AMOLED display, 50 MP triple camera, 256 GB storage.",
        "current_price": 999.00, "original_price": 1099.00,
        "rating": 4.7, "review_count": 8230, "in_stock": True, "quantity": 200,
        "warehouse_location": "WH-EAST-A",
        "tags": ["smartphone", "android", "camera", "flagship"],
        "attributes": {"screen_size": "6.7in", "storage": "256GB", "camera": "50MP"},
        "image_url": "https://cdn.example.com/products/elec-004.jpg",
        "product_url": "https://store.example.com/products/elec-004",
    },
    {
        "id": "elec-005", "name": "BudgetPhone Z5", "brand": "Zara Mobile",
        "category": "electronics", "subcategory": "smartphones", "sku": "ZM-BPZ5-64",
        "description": "6.4\" LCD, 13 MP camera, 64 GB storage, 5000 mAh battery.",
        "current_price": 179.99, "original_price": 229.99,
        "rating": 3.9, "review_count": 4120, "in_stock": True, "quantity": 350,
        "warehouse_location": "WH-CENTRAL",
        "tags": ["smartphone", "budget", "android"],
        "attributes": {"screen_size": "6.4in", "storage": "64GB", "battery": "5000mAh"},
        "image_url": "https://cdn.example.com/products/elec-005.jpg",
        "product_url": "https://store.example.com/products/elec-005",
    },
    # ── Electronics / Audio ──────────────────────────────────────────────────
    {
        "id": "elec-006", "name": "SoundMax ANC Headphones", "brand": "SoundMax",
        "category": "electronics", "subcategory": "audio", "sku": "SM-ANC-PRO",
        "description": "Over-ear ANC headphones, 30 hr battery, Hi-Res audio.",
        "current_price": 299.00, "original_price": 349.00,
        "rating": 4.7, "review_count": 3410, "in_stock": True, "quantity": 75,
        "warehouse_location": "WH-EAST-B",
        "tags": ["headphones", "anc", "wireless", "audio"],
        "attributes": {"type": "over-ear", "battery": "30hr", "connectivity": "Bluetooth 5.2"},
        "image_url": "https://cdn.example.com/products/elec-006.jpg",
        "product_url": "https://store.example.com/products/elec-006",
    },
    {
        "id": "elec-007", "name": "BassDrops Pro Earbuds", "brand": "SoundMax",
        "category": "electronics", "subcategory": "audio", "sku": "SM-BD-PRO",
        "description": "True wireless earbuds, 8 hr playback + 24 hr case, IPX5.",
        "current_price": 129.99, "original_price": 149.99,
        "rating": 4.5, "review_count": 6700, "in_stock": True, "quantity": 180,
        "warehouse_location": "WH-EAST-B",
        "tags": ["earbuds", "tws", "wireless", "ipx5"],
        "attributes": {"battery": "8hr+24hr", "water_resistance": "IPX5"},
        "image_url": "https://cdn.example.com/products/elec-007.jpg",
        "product_url": "https://store.example.com/products/elec-007",
    },
    {
        "id": "elec-008", "name": "HomePod Studio Speaker", "brand": "Acoustica",
        "category": "electronics", "subcategory": "audio", "sku": "AC-HPS-360",
        "description": "360-degree room-filling sound, smart assistant built-in.",
        "current_price": 249.00, "original_price": 299.00,
        "rating": 4.4, "review_count": 1200, "in_stock": False, "quantity": 0,
        "warehouse_location": "WH-WEST-A",
        "tags": ["speaker", "smart", "home"],
        "attributes": {"connectivity": "Wi-Fi, Bluetooth 5.0", "assistant": "built-in"},
        "image_url": "https://cdn.example.com/products/elec-008.jpg",
        "product_url": "https://store.example.com/products/elec-008",
    },
    # ── Electronics / Tablets ────────────────────────────────────────────────
    {
        "id": "elec-009", "name": "TabletPro 12 Wi-Fi", "brand": "Nexus",
        "category": "electronics", "subcategory": "tablets", "sku": "NX-TP12-128",
        "description": "12\" 2K display, 128 GB, stylus support, all-day battery.",
        "current_price": 649.00, "original_price": 749.00,
        "rating": 4.6, "review_count": 2100, "in_stock": True, "quantity": 60,
        "warehouse_location": "WH-CENTRAL",
        "tags": ["tablet", "stylus", "productivity"],
        "attributes": {"screen_size": "12in", "storage": "128GB", "connectivity": "Wi-Fi 6"},
        "image_url": "https://cdn.example.com/products/elec-009.jpg",
        "product_url": "https://store.example.com/products/elec-009",
    },
    # ── Electronics / Cameras ────────────────────────────────────────────────
    {
        "id": "elec-010", "name": "SnapShot Mirrorless 4K", "brand": "Optica",
        "category": "electronics", "subcategory": "cameras", "sku": "OP-SS4K-24",
        "description": "24 MP APS-C mirrorless, 4K video, 5-axis IBIS.",
        "current_price": 1099.00, "original_price": 1299.00,
        "rating": 4.8, "review_count": 870, "in_stock": True, "quantity": 22,
        "warehouse_location": "WH-WEST-A",
        "tags": ["camera", "mirrorless", "4k", "photography"],
        "attributes": {"megapixels": "24MP", "video": "4K 60fps", "sensor": "APS-C"},
        "image_url": "https://cdn.example.com/products/elec-010.jpg",
        "product_url": "https://store.example.com/products/elec-010",
    },
    # ── Electronics / Wearables ──────────────────────────────────────────────
    {
        "id": "elec-011", "name": "FitBand Ultra Watch", "brand": "FitTech",
        "category": "electronics", "subcategory": "wearables", "sku": "FT-FBU-GPS",
        "description": "GPS smartwatch, heart rate, SpO2, sleep tracking, 7-day battery.",
        "current_price": 249.00, "original_price": 299.00,
        "rating": 4.5, "review_count": 5600, "in_stock": True, "quantity": 134,
        "warehouse_location": "WH-EAST-A",
        "tags": ["smartwatch", "fitness", "gps", "health"],
        "attributes": {"battery": "7 days", "sensors": "HR, SpO2, GPS"},
        "image_url": "https://cdn.example.com/products/elec-011.jpg",
        "product_url": "https://store.example.com/products/elec-011",
    },
    {
        "id": "elec-012", "name": "SmartRing Health Monitor", "brand": "RingTech",
        "category": "electronics", "subcategory": "wearables", "sku": "RT-SR-V2",
        "description": "Lightweight ring tracker for sleep, HRV, readiness score.",
        "current_price": 299.00, "original_price": 349.00,
        "rating": 4.3, "review_count": 2200, "in_stock": True, "quantity": 80,
        "warehouse_location": "WH-EAST-A",
        "tags": ["ring", "sleep", "hrv", "health"],
        "attributes": {"battery": "5 days", "water_resistance": "100m"},
        "image_url": "https://cdn.example.com/products/elec-012.jpg",
        "product_url": "https://store.example.com/products/elec-012",
    },
    # ── Electronics / Smart Home ─────────────────────────────────────────────
    {
        "id": "elec-013", "name": "SmartHub Pro Router", "brand": "NetWave",
        "category": "electronics", "subcategory": "smart_home", "sku": "NW-SHP-AX6",
        "description": "Wi-Fi 6E tri-band router, 6 Gbps combined, 8-stream MU-MIMO.",
        "current_price": 349.00, "original_price": 399.00,
        "rating": 4.7, "review_count": 1400, "in_stock": True, "quantity": 55,
        "warehouse_location": "WH-CENTRAL",
        "tags": ["router", "wifi6e", "networking", "smart_home"],
        "attributes": {"standard": "Wi-Fi 6E", "speed": "6 Gbps", "ports": "4x Gigabit"},
        "image_url": "https://cdn.example.com/products/elec-013.jpg",
        "product_url": "https://store.example.com/products/elec-013",
    },
    {
        "id": "elec-014", "name": "DoorBell Cam 4K", "brand": "SecureHome",
        "category": "electronics", "subcategory": "smart_home", "sku": "SH-DBC-4K",
        "description": "4K video doorbell, night vision, two-way audio, local storage.",
        "current_price": 179.99, "original_price": 219.99,
        "rating": 4.4, "review_count": 3100, "in_stock": True, "quantity": 95,
        "warehouse_location": "WH-CENTRAL",
        "tags": ["doorbell", "camera", "4k", "security"],
        "attributes": {"resolution": "4K", "storage": "Local + Cloud"},
        "image_url": "https://cdn.example.com/products/elec-014.jpg",
        "product_url": "https://store.example.com/products/elec-014",
    },
    # ── Clothing / Men's ─────────────────────────────────────────────────────
    {
        "id": "clth-001", "name": "Classic Oxford Dress Shirt", "brand": "FormalEdge",
        "category": "clothing", "subcategory": "mens_shirts", "sku": "FE-ODS-WHT-L",
        "description": "100% cotton Oxford dress shirt, slim fit, wrinkle-resistant.",
        "current_price": 49.99, "original_price": 69.99,
        "rating": 4.4, "review_count": 1800, "in_stock": True, "quantity": 230,
        "warehouse_location": "WH-SOUTH",
        "tags": ["shirt", "formal", "oxford", "cotton"],
        "attributes": {"material": "100% Cotton", "fit": "Slim", "care": "Machine wash"},
        "image_url": "https://cdn.example.com/products/clth-001.jpg",
        "product_url": "https://store.example.com/products/clth-001",
    },
    {
        "id": "clth-002", "name": "Slim-Fit Chino Pants", "brand": "UrbanCraft",
        "category": "clothing", "subcategory": "mens_pants", "sku": "UC-SFC-KHK-32",
        "description": "Stretch chino pants, slim fit, khaki, 4-way stretch fabric.",
        "current_price": 59.99, "original_price": 79.99,
        "rating": 4.3, "review_count": 2200, "in_stock": True, "quantity": 180,
        "warehouse_location": "WH-SOUTH",
        "tags": ["pants", "chino", "slim", "stretch"],
        "attributes": {"material": "98% Cotton, 2% Elastane", "fit": "Slim"},
        "image_url": "https://cdn.example.com/products/clth-002.jpg",
        "product_url": "https://store.example.com/products/clth-002",
    },
    {
        "id": "clth-003", "name": "Premium Merino Crew Sweater", "brand": "WoolCraft",
        "category": "clothing", "subcategory": "mens_sweaters", "sku": "WC-PMC-NVY-M",
        "description": "Extra-fine 100% Merino wool, crew neck, anti-itch treatment.",
        "current_price": 89.99, "original_price": 119.99,
        "rating": 4.7, "review_count": 980, "in_stock": True, "quantity": 75,
        "warehouse_location": "WH-SOUTH",
        "tags": ["sweater", "merino", "wool", "crew"],
        "attributes": {"material": "100% Merino Wool", "fit": "Regular"},
        "image_url": "https://cdn.example.com/products/clth-003.jpg",
        "product_url": "https://store.example.com/products/clth-003",
    },
    {
        "id": "clth-004", "name": "Athletic Performance Tee", "brand": "SportWave",
        "category": "clothing", "subcategory": "mens_activewear", "sku": "SW-APT-BLK-XL",
        "description": "Moisture-wicking polyester tee, UPF 30, 4-way stretch.",
        "current_price": 34.99, "original_price": 44.99,
        "rating": 4.5, "review_count": 4400, "in_stock": True, "quantity": 400,
        "warehouse_location": "WH-SOUTH",
        "tags": ["tshirt", "athletic", "moisture-wicking", "gym"],
        "attributes": {"material": "100% Recycled Polyester", "upf": "30"},
        "image_url": "https://cdn.example.com/products/clth-004.jpg",
        "product_url": "https://store.example.com/products/clth-004",
    },
    # ── Clothing / Women's ───────────────────────────────────────────────────
    {
        "id": "clth-005", "name": "Floral Wrap Midi Dress", "brand": "BloomStyle",
        "category": "clothing", "subcategory": "womens_dresses", "sku": "BS-FWM-FLR-S",
        "description": "Midi wrap dress, floral print, viscose fabric, V-neck.",
        "current_price": 64.99, "original_price": 89.99,
        "rating": 4.6, "review_count": 3100, "in_stock": True, "quantity": 140,
        "warehouse_location": "WH-SOUTH",
        "tags": ["dress", "midi", "floral", "wrap"],
        "attributes": {"material": "100% Viscose", "length": "Midi", "neckline": "V-Neck"},
        "image_url": "https://cdn.example.com/products/clth-005.jpg",
        "product_url": "https://store.example.com/products/clth-005",
    },
    {
        "id": "clth-006", "name": "High-Rise Skinny Jeans", "brand": "DenimLux",
        "category": "clothing", "subcategory": "womens_jeans", "sku": "DL-HRS-IND-28",
        "description": "High-rise skinny jeans, stretch denim, mid-wash indigo.",
        "current_price": 79.99, "original_price": 99.99,
        "rating": 4.4, "review_count": 5600, "in_stock": True, "quantity": 210,
        "warehouse_location": "WH-SOUTH",
        "tags": ["jeans", "skinny", "high-rise", "denim"],
        "attributes": {"material": "92% Cotton, 6% Polyester, 2% Elastane", "rise": "High"},
        "image_url": "https://cdn.example.com/products/clth-006.jpg",
        "product_url": "https://store.example.com/products/clth-006",
    },
    {
        "id": "clth-007", "name": "Yoga Leggings 7/8", "brand": "FlexFit",
        "category": "clothing", "subcategory": "womens_activewear", "sku": "FF-YL78-BLK-M",
        "description": "High-waist 7/8 leggings, 4-way stretch, squat-proof, pockets.",
        "current_price": 54.99, "original_price": 69.99,
        "rating": 4.8, "review_count": 9800, "in_stock": True, "quantity": 500,
        "warehouse_location": "WH-SOUTH",
        "tags": ["leggings", "yoga", "activewear", "pockets"],
        "attributes": {"material": "80% Nylon, 20% Spandex", "length": "7/8"},
        "image_url": "https://cdn.example.com/products/clth-007.jpg",
        "product_url": "https://store.example.com/products/clth-007",
    },
    {
        "id": "clth-008", "name": "Cashmere V-Neck Cardigan", "brand": "LuxeKnit",
        "category": "clothing", "subcategory": "womens_sweaters", "sku": "LK-CVC-CRM-L",
        "description": "Pure cashmere cardigan, V-neck, relaxed fit, lightweight.",
        "current_price": 149.00, "original_price": 199.00,
        "rating": 4.9, "review_count": 720, "in_stock": True, "quantity": 40,
        "warehouse_location": "WH-SOUTH",
        "tags": ["cardigan", "cashmere", "luxury", "knitwear"],
        "attributes": {"material": "100% Cashmere", "fit": "Relaxed"},
        "image_url": "https://cdn.example.com/products/clth-008.jpg",
        "product_url": "https://store.example.com/products/clth-008",
    },
    # ── Clothing / Footwear ──────────────────────────────────────────────────
    {
        "id": "clth-009", "name": "Trail Runner Pro Sneakers", "brand": "TerrainStep",
        "category": "clothing", "subcategory": "footwear", "sku": "TS-TRP-GRY-10",
        "description": "Responsive trail running shoe, Vibram outsole, waterproof.",
        "current_price": 139.99, "original_price": 169.99,
        "rating": 4.6, "review_count": 2900, "in_stock": True, "quantity": 88,
        "warehouse_location": "WH-SOUTH",
        "tags": ["shoes", "trail", "running", "waterproof"],
        "attributes": {"sole": "Vibram", "waterproof": True},
        "image_url": "https://cdn.example.com/products/clth-009.jpg",
        "product_url": "https://store.example.com/products/clth-009",
    },
    {
        "id": "clth-010", "name": "Classic Leather Oxford Shoes", "brand": "CordoniCraft",
        "category": "clothing", "subcategory": "footwear", "sku": "CC-CLO-BRN-9",
        "description": "Full-grain leather Oxford, Goodyear welt, leather sole.",
        "current_price": 219.00, "original_price": 279.00,
        "rating": 4.7, "review_count": 640, "in_stock": True, "quantity": 35,
        "warehouse_location": "WH-SOUTH",
        "tags": ["shoes", "oxford", "leather", "formal"],
        "attributes": {"material": "Full-Grain Leather", "sole": "Leather", "construction": "Goodyear Welt"},
        "image_url": "https://cdn.example.com/products/clth-010.jpg",
        "product_url": "https://store.example.com/products/clth-010",
    },
    # ── Books / Fiction ──────────────────────────────────────────────────────
    {
        "id": "book-001", "name": "The Midnight Algorithm", "brand": "PageTurn Press",
        "category": "books", "subcategory": "fiction", "sku": "PT-TMA-HC",
        "description": "A techno-thriller following an AI researcher uncovering a global conspiracy.",
        "current_price": 24.99, "original_price": 27.99,
        "rating": 4.5, "review_count": 12400, "in_stock": True, "quantity": 320,
        "warehouse_location": "WH-EAST-A",
        "tags": ["fiction", "thriller", "ai", "bestseller"],
        "attributes": {"format": "Hardcover", "pages": 412, "language": "English"},
        "image_url": "https://cdn.example.com/products/book-001.jpg",
        "product_url": "https://store.example.com/products/book-001",
    },
    {
        "id": "book-002", "name": "Stars Beyond the Veil", "brand": "CosmicBooks",
        "category": "books", "subcategory": "fiction", "sku": "CB-SBV-PB",
        "description": "Epic space opera — humanity's first contact with a dying civilization.",
        "current_price": 14.99, "original_price": 16.99,
        "rating": 4.7, "review_count": 8900, "in_stock": True, "quantity": 450,
        "warehouse_location": "WH-EAST-A",
        "tags": ["scifi", "space opera", "fiction"],
        "attributes": {"format": "Paperback", "pages": 528, "series": "Veil Trilogy Book 1"},
        "image_url": "https://cdn.example.com/products/book-002.jpg",
        "product_url": "https://store.example.com/products/book-002",
    },
    {
        "id": "book-003", "name": "The Silent Orchard", "brand": "Willowmere Press",
        "category": "books", "subcategory": "fiction", "sku": "WP-TSO-HC",
        "description": "Literary fiction — a multigenerational saga set in rural England.",
        "current_price": 22.99, "original_price": 26.99,
        "rating": 4.6, "review_count": 5300, "in_stock": True, "quantity": 195,
        "warehouse_location": "WH-EAST-A",
        "tags": ["literary", "fiction", "saga", "historical"],
        "attributes": {"format": "Hardcover", "pages": 480, "award": "Booker Shortlist"},
        "image_url": "https://cdn.example.com/products/book-003.jpg",
        "product_url": "https://store.example.com/products/book-003",
    },
    # ── Books / Non-Fiction ──────────────────────────────────────────────────
    {
        "id": "book-004", "name": "The AI Economy", "brand": "HorizonPress",
        "category": "books", "subcategory": "non_fiction", "sku": "HP-AIE-HC",
        "description": "A comprehensive guide to how AI is reshaping global markets.",
        "current_price": 28.99, "original_price": 34.99,
        "rating": 4.4, "review_count": 3200, "in_stock": True, "quantity": 250,
        "warehouse_location": "WH-EAST-A",
        "tags": ["business", "ai", "economics", "non-fiction"],
        "attributes": {"format": "Hardcover", "pages": 356},
        "image_url": "https://cdn.example.com/products/book-004.jpg",
        "product_url": "https://store.example.com/products/book-004",
    },
    {
        "id": "book-005", "name": "Atomic Discipline", "brand": "MindSet Books",
        "category": "books", "subcategory": "non_fiction", "sku": "MB-ADP-PB",
        "description": "Science-backed framework for building lasting habits and focus.",
        "current_price": 16.99, "original_price": 19.99,
        "rating": 4.8, "review_count": 24000, "in_stock": True, "quantity": 800,
        "warehouse_location": "WH-EAST-A",
        "tags": ["self-help", "habits", "productivity", "bestseller"],
        "attributes": {"format": "Paperback", "pages": 320},
        "image_url": "https://cdn.example.com/products/book-005.jpg",
        "product_url": "https://store.example.com/products/book-005",
    },
    {
        "id": "book-006", "name": "Python for Data Science", "brand": "TechPub",
        "category": "books", "subcategory": "technical", "sku": "TP-PDS-4E",
        "description": "4th edition — pandas, NumPy, scikit-learn, and visualization.",
        "current_price": 44.99, "original_price": 54.99,
        "rating": 4.7, "review_count": 6100, "in_stock": True, "quantity": 300,
        "warehouse_location": "WH-EAST-A",
        "tags": ["python", "data-science", "programming", "technical"],
        "attributes": {"format": "Paperback", "pages": 620, "edition": "4th"},
        "image_url": "https://cdn.example.com/products/book-006.jpg",
        "product_url": "https://store.example.com/products/book-006",
    },
    {
        "id": "book-007", "name": "Designing AI Systems", "brand": "TechPub",
        "category": "books", "subcategory": "technical", "sku": "TP-DAS-HC",
        "description": "From concept to production — architecture patterns for AI products.",
        "current_price": 49.99, "original_price": 59.99,
        "rating": 4.6, "review_count": 2400, "in_stock": True, "quantity": 170,
        "warehouse_location": "WH-EAST-A",
        "tags": ["ai", "system-design", "architecture", "technical"],
        "attributes": {"format": "Hardcover", "pages": 480},
        "image_url": "https://cdn.example.com/products/book-007.jpg",
        "product_url": "https://store.example.com/products/book-007",
    },
    # ── Home / Kitchen ────────────────────────────────────────────────────────
    {
        "id": "home-001", "name": "Precision Pour-Over Coffee Set", "brand": "BrewCraft",
        "category": "home", "subcategory": "kitchen", "sku": "BC-PPO-SET",
        "description": "Borosilicate glass carafe, gooseneck kettle, scale — barista kit.",
        "current_price": 89.99, "original_price": 119.99,
        "rating": 4.8, "review_count": 3400, "in_stock": True, "quantity": 110,
        "warehouse_location": "WH-CENTRAL",
        "tags": ["coffee", "pour-over", "barista", "kitchen"],
        "attributes": {"capacity": "600ml", "material": "Borosilicate Glass"},
        "image_url": "https://cdn.example.com/products/home-001.jpg",
        "product_url": "https://store.example.com/products/home-001",
    },
    {
        "id": "home-002", "name": "Smart Air Fryer XL 6Qt", "brand": "ChefTech",
        "category": "home", "subcategory": "kitchen", "sku": "CT-SAF-6QT",
        "description": "6-quart digital air fryer, 12 presets, Wi-Fi app control.",
        "current_price": 129.99, "original_price": 159.99,
        "rating": 4.5, "review_count": 7800, "in_stock": True, "quantity": 220,
        "warehouse_location": "WH-CENTRAL",
        "tags": ["air fryer", "kitchen", "smart", "appliance"],
        "attributes": {"capacity": "6 Quart", "connectivity": "Wi-Fi"},
        "image_url": "https://cdn.example.com/products/home-002.jpg",
        "product_url": "https://store.example.com/products/home-002",
    },
    {
        "id": "home-003", "name": "Professional Chef Knife Set", "brand": "KnifeForge",
        "category": "home", "subcategory": "kitchen", "sku": "KF-PCK-8PC",
        "description": "8-piece German steel knife set, full-tang, ergonomic handles.",
        "current_price": 179.99, "original_price": 229.99,
        "rating": 4.7, "review_count": 2100, "in_stock": True, "quantity": 85,
        "warehouse_location": "WH-CENTRAL",
        "tags": ["knives", "chef", "kitchen", "german-steel"],
        "attributes": {"material": "High-Carbon German Steel", "pieces": 8},
        "image_url": "https://cdn.example.com/products/home-003.jpg",
        "product_url": "https://store.example.com/products/home-003",
    },
    {
        "id": "home-004", "name": "Espresso Machine Barista Pro", "brand": "BrewCraft",
        "category": "home", "subcategory": "kitchen", "sku": "BC-EMP-15B",
        "description": "15-bar espresso machine, built-in grinder, steam wand.",
        "current_price": 599.00, "original_price": 699.00,
        "rating": 4.6, "review_count": 1500, "in_stock": True, "quantity": 42,
        "warehouse_location": "WH-CENTRAL",
        "tags": ["espresso", "coffee", "barista", "grinder"],
        "attributes": {"pressure": "15 bar", "grinder": "Built-in", "tank": "2L"},
        "image_url": "https://cdn.example.com/products/home-004.jpg",
        "product_url": "https://store.example.com/products/home-004",
    },
    # ── Home / Furniture ──────────────────────────────────────────────────────
    {
        "id": "home-005", "name": "Ergonomic Office Chair", "brand": "ErgoDesk",
        "category": "home", "subcategory": "furniture", "sku": "ED-EOC-BLK",
        "description": "Lumbar support, adjustable armrests, mesh back, 4D headrest.",
        "current_price": 449.00, "original_price": 599.00,
        "rating": 4.7, "review_count": 4200, "in_stock": True, "quantity": 65,
        "warehouse_location": "WH-WEST-B",
        "tags": ["chair", "ergonomic", "office", "mesh"],
        "attributes": {"material": "Mesh + Foam Seat", "max_weight": "300 lbs", "warranty": "5 years"},
        "image_url": "https://cdn.example.com/products/home-005.jpg",
        "product_url": "https://store.example.com/products/home-005",
    },
    {
        "id": "home-006", "name": "Standing Desk Electric 60\"", "brand": "ErgoDesk",
        "category": "home", "subcategory": "furniture", "sku": "ED-SDE-60B",
        "description": "60\" electric sit-stand desk, dual-motor, memory settings.",
        "current_price": 649.00, "original_price": 799.00,
        "rating": 4.6, "review_count": 2800, "in_stock": True, "quantity": 38,
        "warehouse_location": "WH-WEST-B",
        "tags": ["desk", "standing", "electric", "adjustable"],
        "attributes": {"width": "60in", "motors": 2, "height_range": "24-50in"},
        "image_url": "https://cdn.example.com/products/home-006.jpg",
        "product_url": "https://store.example.com/products/home-006",
    },
    {
        "id": "home-007", "name": "Bookshelf Industrial 5-Tier", "brand": "RusticHome",
        "category": "home", "subcategory": "furniture", "sku": "RH-BIS-5T",
        "description": "5-tier industrial bookshelf, solid pine shelves, steel frame.",
        "current_price": 149.99, "original_price": 189.99,
        "rating": 4.5, "review_count": 3600, "in_stock": True, "quantity": 120,
        "warehouse_location": "WH-WEST-B",
        "tags": ["bookshelf", "industrial", "storage", "wood"],
        "attributes": {"tiers": 5, "material": "Pine + Steel", "weight_capacity": "330 lbs"},
        "image_url": "https://cdn.example.com/products/home-007.jpg",
        "product_url": "https://store.example.com/products/home-007",
    },
    # ── Home / Bedding ────────────────────────────────────────────────────────
    {
        "id": "home-008", "name": "Bamboo Cooling Sheet Set Queen", "brand": "DreamSleep",
        "category": "home", "subcategory": "bedding", "sku": "DS-BCS-QN",
        "description": "100% organic bamboo, temperature-regulating, 300-thread-count.",
        "current_price": 89.99, "original_price": 119.99,
        "rating": 4.8, "review_count": 6100, "in_stock": True, "quantity": 175,
        "warehouse_location": "WH-CENTRAL",
        "tags": ["sheets", "bamboo", "cooling", "bedding"],
        "attributes": {"material": "Bamboo", "thread_count": 300, "size": "Queen"},
        "image_url": "https://cdn.example.com/products/home-008.jpg",
        "product_url": "https://store.example.com/products/home-008",
    },
    {
        "id": "home-009", "name": "Down Alternative Comforter King", "brand": "DreamSleep",
        "category": "home", "subcategory": "bedding", "sku": "DS-DAC-KG",
        "description": "All-season down-alternative comforter, hypoallergenic, 400 GSM.",
        "current_price": 79.99, "original_price": 99.99,
        "rating": 4.6, "review_count": 4500, "in_stock": True, "quantity": 210,
        "warehouse_location": "WH-CENTRAL",
        "tags": ["comforter", "down-alternative", "hypoallergenic", "bedding"],
        "attributes": {"fill": "400 GSM", "size": "King", "hypoallergenic": True},
        "image_url": "https://cdn.example.com/products/home-009.jpg",
        "product_url": "https://store.example.com/products/home-009",
    },
    # ── Home / Cleaning ────────────────────────────────────────────────────────
    {
        "id": "home-010", "name": "Robot Vacuum Pro X", "brand": "CleanBot",
        "category": "home", "subcategory": "cleaning", "sku": "CB-RVP-X",
        "description": "LiDAR navigation, 4000 Pa suction, self-emptying base, app control.",
        "current_price": 549.00, "original_price": 699.00,
        "rating": 4.7, "review_count": 5200, "in_stock": True, "quantity": 72,
        "warehouse_location": "WH-CENTRAL",
        "tags": ["robot", "vacuum", "lidar", "smart"],
        "attributes": {"suction": "4000 Pa", "navigation": "LiDAR", "self_empty": True},
        "image_url": "https://cdn.example.com/products/home-010.jpg",
        "product_url": "https://store.example.com/products/home-010",
    },
    # ── Home / Lighting ────────────────────────────────────────────────────────
    {
        "id": "home-011", "name": "Smart LED Strip Lights 16ft", "brand": "LumiHome",
        "category": "home", "subcategory": "lighting", "sku": "LH-SLS-16",
        "description": "16 ft RGBIC smart LED strip, music sync, app + voice control.",
        "current_price": 39.99, "original_price": 54.99,
        "rating": 4.4, "review_count": 8900, "in_stock": True, "quantity": 600,
        "warehouse_location": "WH-CENTRAL",
        "tags": ["led", "smart", "rgb", "lighting"],
        "attributes": {"length": "16ft", "type": "RGBIC", "control": "App + Voice"},
        "image_url": "https://cdn.example.com/products/home-011.jpg",
        "product_url": "https://store.example.com/products/home-011",
    },
    {
        "id": "home-012", "name": "Arched Floor Lamp Linen Shade", "brand": "GlowDecor",
        "category": "home", "subcategory": "lighting", "sku": "GD-AFL-LIN",
        "description": "Adjustable arched floor lamp, linen shade, matte black finish.",
        "current_price": 89.99, "original_price": 119.99,
        "rating": 4.5, "review_count": 1900, "in_stock": True, "quantity": 95,
        "warehouse_location": "WH-WEST-B",
        "tags": ["lamp", "floor", "linen", "decor"],
        "attributes": {"height": "65in", "bulb": "E26 (not included)", "finish": "Matte Black"},
        "image_url": "https://cdn.example.com/products/home-012.jpg",
        "product_url": "https://store.example.com/products/home-012",
    },
    # ── More Electronics ──────────────────────────────────────────────────────
    {
        "id": "elec-015", "name": "4K Monitor 27\" IPS", "brand": "Nexus",
        "category": "electronics", "subcategory": "monitors", "sku": "NX-4KM-27",
        "description": "27\" 4K UHD IPS, 144 Hz, USB-C 90W, HDR600.",
        "current_price": 499.00, "original_price": 649.00,
        "rating": 4.7, "review_count": 3300, "in_stock": True, "quantity": 58,
        "warehouse_location": "WH-WEST-A",
        "tags": ["monitor", "4k", "ips", "usb-c"],
        "attributes": {"resolution": "3840x2160", "refresh_rate": "144Hz", "panel": "IPS"},
        "image_url": "https://cdn.example.com/products/elec-015.jpg",
        "product_url": "https://store.example.com/products/elec-015",
    },
    {
        "id": "elec-016", "name": "Mechanical Keyboard TKL RGB", "brand": "KeyForce",
        "category": "electronics", "subcategory": "peripherals", "sku": "KF-MKT-RED",
        "description": "TKL mechanical keyboard, red linear switches, per-key RGB.",
        "current_price": 89.99, "original_price": 119.99,
        "rating": 4.6, "review_count": 4100, "in_stock": True, "quantity": 130,
        "warehouse_location": "WH-WEST-A",
        "tags": ["keyboard", "mechanical", "rgb", "tkl"],
        "attributes": {"switches": "Red Linear", "layout": "TKL", "connection": "USB-C"},
        "image_url": "https://cdn.example.com/products/elec-016.jpg",
        "product_url": "https://store.example.com/products/elec-016",
    },
    {
        "id": "elec-017", "name": "Gaming Mouse 25K DPI", "brand": "VortexPC",
        "category": "electronics", "subcategory": "peripherals", "sku": "VP-GM25K",
        "description": "25,600 DPI optical sensor, 7 programmable buttons, 70hr battery.",
        "current_price": 79.99, "original_price": 99.99,
        "rating": 4.7, "review_count": 5800, "in_stock": True, "quantity": 200,
        "warehouse_location": "WH-WEST-A",
        "tags": ["mouse", "gaming", "wireless", "25k-dpi"],
        "attributes": {"dpi": 25600, "buttons": 7, "battery": "70hr"},
        "image_url": "https://cdn.example.com/products/elec-017.jpg",
        "product_url": "https://store.example.com/products/elec-017",
    },
    {
        "id": "elec-018", "name": "Portable SSD 2TB USB-C", "brand": "DataVault",
        "category": "electronics", "subcategory": "storage", "sku": "DV-SSD-2TB",
        "description": "2 TB portable NVMe SSD, 1,050 MB/s read, rugged, pocket-sized.",
        "current_price": 159.99, "original_price": 199.99,
        "rating": 4.8, "review_count": 6700, "in_stock": True, "quantity": 145,
        "warehouse_location": "WH-EAST-B",
        "tags": ["ssd", "portable", "storage", "nvme"],
        "attributes": {"capacity": "2TB", "read_speed": "1050 MB/s", "interface": "USB-C 3.2"},
        "image_url": "https://cdn.example.com/products/elec-018.jpg",
        "product_url": "https://store.example.com/products/elec-018",
    },
    {
        "id": "elec-019", "name": "65\" QLED Smart TV", "brand": "VisionMax",
        "category": "electronics", "subcategory": "televisions", "sku": "VM-QLED-65",
        "description": "65\" QLED 4K 120 Hz, HDR10+, Dolby Vision, built-in streaming.",
        "current_price": 1299.00, "original_price": 1799.00,
        "rating": 4.6, "review_count": 4300, "in_stock": True, "quantity": 28,
        "warehouse_location": "WH-WEST-B",
        "tags": ["tv", "qled", "4k", "smart"],
        "attributes": {"size": "65in", "resolution": "4K", "refresh_rate": "120Hz", "hdr": "HDR10+"},
        "image_url": "https://cdn.example.com/products/elec-019.jpg",
        "product_url": "https://store.example.com/products/elec-019",
    },
    {
        "id": "elec-020", "name": "USB-C Hub 12-in-1", "brand": "HubPro",
        "category": "electronics", "subcategory": "peripherals", "sku": "HP-UCH-12",
        "description": "12-port USB-C hub: 4K HDMI, 4x USB-A, SD, Ethernet, 100W PD.",
        "current_price": 59.99, "original_price": 79.99,
        "rating": 4.5, "review_count": 9200, "in_stock": True, "quantity": 380,
        "warehouse_location": "WH-EAST-B",
        "tags": ["usb-c", "hub", "dongle", "multiport"],
        "attributes": {"ports": 12, "pd": "100W", "video": "4K@60Hz"},
        "image_url": "https://cdn.example.com/products/elec-020.jpg",
        "product_url": "https://store.example.com/products/elec-020",
    },
    # ── More Clothing ─────────────────────────────────────────────────────────
    {
        "id": "clth-011", "name": "Packable Down Jacket", "brand": "NordPeak",
        "category": "clothing", "subcategory": "outerwear", "sku": "NP-PDJ-BLU-M",
        "description": "800-fill power down, packs into its own pocket, DWR finish.",
        "current_price": 149.99, "original_price": 199.99,
        "rating": 4.7, "review_count": 3800, "in_stock": True, "quantity": 95,
        "warehouse_location": "WH-SOUTH",
        "tags": ["jacket", "down", "packable", "winter"],
        "attributes": {"fill_power": 800, "weight": "280g", "packable": True},
        "image_url": "https://cdn.example.com/products/clth-011.jpg",
        "product_url": "https://store.example.com/products/clth-011",
    },
    {
        "id": "clth-012", "name": "Waterproof Rain Jacket", "brand": "NordPeak",
        "category": "clothing", "subcategory": "outerwear", "sku": "NP-WRJ-GRN-M",
        "description": "3-layer Gore-Tex waterproof jacket, seam-sealed, pit zips.",
        "current_price": 289.00, "original_price": 379.00,
        "rating": 4.8, "review_count": 1400, "in_stock": True, "quantity": 50,
        "warehouse_location": "WH-SOUTH",
        "tags": ["jacket", "rain", "gore-tex", "waterproof"],
        "attributes": {"waterproofing": "Gore-Tex 3L", "seam": "Sealed"},
        "image_url": "https://cdn.example.com/products/clth-012.jpg",
        "product_url": "https://store.example.com/products/clth-012",
    },
    {
        "id": "clth-013", "name": "Classic Snapback Cap", "brand": "CapKing",
        "category": "clothing", "subcategory": "accessories", "sku": "CK-CSB-BLK",
        "description": "6-panel structured snapback, embroidered logo, adjustable.",
        "current_price": 29.99, "original_price": 39.99,
        "rating": 4.4, "review_count": 3200, "in_stock": True, "quantity": 500,
        "warehouse_location": "WH-SOUTH",
        "tags": ["hat", "cap", "snapback", "streetwear"],
        "attributes": {"panels": 6, "adjustable": True, "material": "Cotton Twill"},
        "image_url": "https://cdn.example.com/products/clth-013.jpg",
        "product_url": "https://store.example.com/products/clth-013",
    },
    # ── More Books ────────────────────────────────────────────────────────────
    {
        "id": "book-008", "name": "The Stoic CEO", "brand": "MindSet Books",
        "category": "books", "subcategory": "non_fiction", "sku": "MB-TSC-HC",
        "description": "Ancient Stoic wisdom applied to modern leadership and decision-making.",
        "current_price": 25.99, "original_price": 29.99,
        "rating": 4.5, "review_count": 7400, "in_stock": True, "quantity": 310,
        "warehouse_location": "WH-EAST-A",
        "tags": ["leadership", "stoicism", "business", "non-fiction"],
        "attributes": {"format": "Hardcover", "pages": 288},
        "image_url": "https://cdn.example.com/products/book-008.jpg",
        "product_url": "https://store.example.com/products/book-008",
    },
    {
        "id": "book-009", "name": "A History of the Internet", "brand": "HorizonPress",
        "category": "books", "subcategory": "non_fiction", "sku": "HP-HIN-PB",
        "description": "From ARPANET to AI — a definitive history of the digital world.",
        "current_price": 18.99, "original_price": 22.99,
        "rating": 4.6, "review_count": 3900, "in_stock": True, "quantity": 260,
        "warehouse_location": "WH-EAST-A",
        "tags": ["history", "internet", "technology", "non-fiction"],
        "attributes": {"format": "Paperback", "pages": 440},
        "image_url": "https://cdn.example.com/products/book-009.jpg",
        "product_url": "https://store.example.com/products/book-009",
    },
    {
        "id": "book-010", "name": "Rust Programming Language", "brand": "TechPub",
        "category": "books", "subcategory": "technical", "sku": "TP-RPL-2E",
        "description": "The official guide to Rust — memory safety without a garbage collector.",
        "current_price": 39.99, "original_price": 49.99,
        "rating": 4.9, "review_count": 5100, "in_stock": True, "quantity": 280,
        "warehouse_location": "WH-EAST-A",
        "tags": ["rust", "programming", "systems", "technical"],
        "attributes": {"format": "Paperback", "pages": 560, "edition": "2nd"},
        "image_url": "https://cdn.example.com/products/book-010.jpg",
        "product_url": "https://store.example.com/products/book-010",
    },
    # ── More Home ──────────────────────────────────────────────────────────────
    {
        "id": "home-013", "name": "Air Purifier HEPA H13 Large Room", "brand": "PureAir",
        "category": "home", "subcategory": "appliances", "sku": "PA-APH-LR",
        "description": "True HEPA H13, covers 1,500 sq ft, removes 99.97% particles.",
        "current_price": 219.00, "original_price": 279.00,
        "rating": 4.7, "review_count": 4800, "in_stock": True, "quantity": 115,
        "warehouse_location": "WH-CENTRAL",
        "tags": ["air purifier", "hepa", "allergy", "appliance"],
        "attributes": {"coverage": "1500 sq ft", "filter": "HEPA H13", "cadr": "330 CFM"},
        "image_url": "https://cdn.example.com/products/home-013.jpg",
        "product_url": "https://store.example.com/products/home-013",
    },
    {
        "id": "home-014", "name": "Weighted Blanket 15lb Queen", "brand": "CalmNest",
        "category": "home", "subcategory": "bedding", "sku": "CN-WBQ-15",
        "description": "15 lb glass-bead weighted blanket, cotton shell, machine washable.",
        "current_price": 69.99, "original_price": 89.99,
        "rating": 4.7, "review_count": 11000, "in_stock": True, "quantity": 340,
        "warehouse_location": "WH-CENTRAL",
        "tags": ["weighted blanket", "sleep", "anxiety", "bedding"],
        "attributes": {"weight": "15 lbs", "size": "Queen", "fill": "Glass Beads"},
        "image_url": "https://cdn.example.com/products/home-014.jpg",
        "product_url": "https://store.example.com/products/home-014",
    },
    {
        "id": "home-015", "name": "Yoga Mat Non-Slip 6mm", "brand": "FlexFit",
        "category": "home", "subcategory": "fitness", "sku": "FF-YMN-6MM",
        "description": "6mm TPE yoga mat, non-slip texture, alignment guides, carry strap.",
        "current_price": 39.99, "original_price": 54.99,
        "rating": 4.6, "review_count": 8200, "in_stock": True, "quantity": 450,
        "warehouse_location": "WH-CENTRAL",
        "tags": ["yoga", "mat", "exercise", "fitness"],
        "attributes": {"thickness": "6mm", "material": "TPE", "length": "72in"},
        "image_url": "https://cdn.example.com/products/home-015.jpg",
        "product_url": "https://store.example.com/products/home-015",
    },
    {
        "id": "home-016", "name": "Adjustable Dumbbell Set 5-50lb", "brand": "IronCraft",
        "category": "home", "subcategory": "fitness", "sku": "IC-ADS-50",
        "description": "Quick-adjust dumbbells, 5–50 lb each, replaces 10 pairs.",
        "current_price": 349.00, "original_price": 449.00,
        "rating": 4.8, "review_count": 6300, "in_stock": False, "quantity": 0,
        "warehouse_location": "WH-WEST-B",
        "tags": ["dumbbells", "weights", "fitness", "home-gym"],
        "attributes": {"range": "5-50 lbs", "increment": "2.5 lbs"},
        "image_url": "https://cdn.example.com/products/home-016.jpg",
        "product_url": "https://store.example.com/products/home-016",
    },
    {
        "id": "home-017", "name": "Aromatherapy Diffuser 500ml", "brand": "ZenHome",
        "category": "home", "subcategory": "wellness", "sku": "ZH-AD500-WD",
        "description": "Ultrasonic essential oil diffuser, LED mood lighting, timer.",
        "current_price": 34.99, "original_price": 44.99,
        "rating": 4.5, "review_count": 7600, "in_stock": True, "quantity": 280,
        "warehouse_location": "WH-CENTRAL",
        "tags": ["diffuser", "aromatherapy", "wellness", "essential oils"],
        "attributes": {"capacity": "500ml", "run_time": "10hr", "lighting": "LED"},
        "image_url": "https://cdn.example.com/products/home-017.jpg",
        "product_url": "https://store.example.com/products/home-017",
    },
    {
        "id": "home-018", "name": "Stainless Steel Water Bottle 32oz", "brand": "HydroVault",
        "category": "home", "subcategory": "kitchen", "sku": "HV-SSB-32",
        "description": "Double-wall vacuum insulated, keeps cold 24hr / hot 12hr, leak-proof.",
        "current_price": 34.99, "original_price": 44.99,
        "rating": 4.8, "review_count": 18000, "in_stock": True, "quantity": 700,
        "warehouse_location": "WH-CENTRAL",
        "tags": ["water bottle", "insulated", "stainless", "hydration"],
        "attributes": {"capacity": "32oz", "insulation": "Double-Wall Vacuum", "material": "18/8 Steel"},
        "image_url": "https://cdn.example.com/products/home-018.jpg",
        "product_url": "https://store.example.com/products/home-018",
    },
    {
        "id": "home-019", "name": "Sous Vide Precision Cooker", "brand": "ChefTech",
        "category": "home", "subcategory": "kitchen", "sku": "CT-SVC-1200",
        "description": "1200W sous vide cooker, 0.1°F precision, Wi-Fi app control.",
        "current_price": 99.99, "original_price": 139.99,
        "rating": 4.7, "review_count": 3200, "in_stock": True, "quantity": 92,
        "warehouse_location": "WH-CENTRAL",
        "tags": ["sous vide", "cooking", "precision", "smart"],
        "attributes": {"power": "1200W", "temp_precision": "0.1°F", "connectivity": "Wi-Fi"},
        "image_url": "https://cdn.example.com/products/home-019.jpg",
        "product_url": "https://store.example.com/products/home-019",
    },
    {
        "id": "home-020", "name": "Blackout Curtains 84\" 2-Panel", "brand": "ShadeCraft",
        "category": "home", "subcategory": "decor", "sku": "SC-BC84-2P",
        "description": "100% blackout curtains, thermal insulated, noise reducing, 2 panels.",
        "current_price": 44.99, "original_price": 59.99,
        "rating": 4.6, "review_count": 9400, "in_stock": True, "quantity": 420,
        "warehouse_location": "WH-WEST-B",
        "tags": ["curtains", "blackout", "thermal", "bedroom"],
        "attributes": {"length": "84in", "panels": 2, "blackout": "100%"},
        "image_url": "https://cdn.example.com/products/home-020.jpg",
        "product_url": "https://store.example.com/products/home-020",
    },
    # ── Additional Electronics ────────────────────────────────────────────────
    {
        "id": "elec-021", "name": "Webcam 4K 60fps", "brand": "ClearCam",
        "category": "electronics", "subcategory": "peripherals", "sku": "CC-WC4K-60",
        "description": "4K 60fps webcam, HDR, AI auto-framing, dual noise-cancelling mics.",
        "current_price": 149.99, "original_price": 199.99,
        "rating": 4.6, "review_count": 4700, "in_stock": True, "quantity": 160,
        "warehouse_location": "WH-EAST-B",
        "tags": ["webcam", "4k", "streaming", "video-call"],
        "attributes": {"resolution": "4K 60fps", "hdr": True, "microphones": 2},
        "image_url": "https://cdn.example.com/products/elec-021.jpg",
        "product_url": "https://store.example.com/products/elec-021",
    },
    {
        "id": "elec-022", "name": "Stream Deck 15-Key", "brand": "KeyForce",
        "category": "electronics", "subcategory": "peripherals", "sku": "KF-SD15",
        "description": "15 customizable LCD keys for streaming, workflow automation.",
        "current_price": 149.99, "original_price": 179.99,
        "rating": 4.8, "review_count": 7800, "in_stock": True, "quantity": 110,
        "warehouse_location": "WH-EAST-B",
        "tags": ["stream deck", "streaming", "productivity", "shortcut"],
        "attributes": {"keys": 15, "display": "LCD per key"},
        "image_url": "https://cdn.example.com/products/elec-022.jpg",
        "product_url": "https://store.example.com/products/elec-022",
    },
    {
        "id": "elec-023", "name": "Wireless Charger Pad 15W", "brand": "ChargeUp",
        "category": "electronics", "subcategory": "accessories", "sku": "CU-WCP-15",
        "description": "15W Qi2 wireless charging pad, compatible with all Qi devices.",
        "current_price": 29.99, "original_price": 39.99,
        "rating": 4.4, "review_count": 11000, "in_stock": True, "quantity": 500,
        "warehouse_location": "WH-EAST-B",
        "tags": ["wireless charger", "qi2", "charging"],
        "attributes": {"power": "15W", "standard": "Qi2"},
        "image_url": "https://cdn.example.com/products/elec-023.jpg",
        "product_url": "https://store.example.com/products/elec-023",
    },
    {
        "id": "elec-024", "name": "Power Bank 26800mAh PD", "brand": "ChargeUp",
        "category": "electronics", "subcategory": "accessories", "sku": "CU-PB-268",
        "description": "26,800 mAh power bank, 65W USB-C PD, charges 3 devices simultaneously.",
        "current_price": 59.99, "original_price": 79.99,
        "rating": 4.7, "review_count": 8300, "in_stock": True, "quantity": 340,
        "warehouse_location": "WH-EAST-B",
        "tags": ["power bank", "portable charger", "65w", "pd"],
        "attributes": {"capacity": "26800mAh", "power": "65W PD", "ports": 3},
        "image_url": "https://cdn.example.com/products/elec-024.jpg",
        "product_url": "https://store.example.com/products/elec-024",
    },
    {
        "id": "elec-025", "name": "Drone 4K Foldable GPS", "brand": "SkyVision",
        "category": "electronics", "subcategory": "drones", "sku": "SV-D4K-GPS",
        "description": "4K stabilized camera drone, 30 min flight, obstacle avoidance, GPS return.",
        "current_price": 399.00, "original_price": 499.00,
        "rating": 4.5, "review_count": 2100, "in_stock": True, "quantity": 45,
        "warehouse_location": "WH-WEST-A",
        "tags": ["drone", "4k", "gps", "aerial"],
        "attributes": {"camera": "4K 30fps", "flight_time": "30 min", "gps": True},
        "image_url": "https://cdn.example.com/products/elec-025.jpg",
        "product_url": "https://store.example.com/products/elec-025",
    },
    # ── Additional Clothing ───────────────────────────────────────────────────
    {
        "id": "clth-014", "name": "Swim Shorts Quick-Dry 7\"", "brand": "CoastalWave",
        "category": "clothing", "subcategory": "swimwear", "sku": "CW-SSQ-7-M",
        "description": "7\" inseam swim shorts, quick-dry fabric, zip pocket, mesh liner.",
        "current_price": 44.99, "original_price": 59.99,
        "rating": 4.5, "review_count": 3700, "in_stock": True, "quantity": 260,
        "warehouse_location": "WH-SOUTH",
        "tags": ["swimwear", "shorts", "quick-dry", "beach"],
        "attributes": {"inseam": "7in", "liner": True, "pocket": "Zip"},
        "image_url": "https://cdn.example.com/products/clth-014.jpg",
        "product_url": "https://store.example.com/products/clth-014",
    },
    {
        "id": "clth-015", "name": "Leather Bifold Wallet RFID", "brand": "Walletcraft",
        "category": "clothing", "subcategory": "accessories", "sku": "WC-LBW-TAN",
        "description": "Full-grain leather bifold wallet, RFID blocking, 8-card slots.",
        "current_price": 49.99, "original_price": 69.99,
        "rating": 4.7, "review_count": 5900, "in_stock": True, "quantity": 320,
        "warehouse_location": "WH-SOUTH",
        "tags": ["wallet", "leather", "rfid", "minimalist"],
        "attributes": {"material": "Full-Grain Leather", "rfid": True, "card_slots": 8},
        "image_url": "https://cdn.example.com/products/clth-015.jpg",
        "product_url": "https://store.example.com/products/clth-015",
    },
    # ── Additional Books ──────────────────────────────────────────────────────
    {
        "id": "book-011", "name": "Thinking in Systems", "brand": "TechPub",
        "category": "books", "subcategory": "non_fiction", "sku": "TP-TIS-PB",
        "description": "A primer on systems thinking — essential for engineers and leaders.",
        "current_price": 17.99, "original_price": 22.99,
        "rating": 4.8, "review_count": 14200, "in_stock": True, "quantity": 480,
        "warehouse_location": "WH-EAST-A",
        "tags": ["systems", "thinking", "engineering", "non-fiction"],
        "attributes": {"format": "Paperback", "pages": 240},
        "image_url": "https://cdn.example.com/products/book-011.jpg",
        "product_url": "https://store.example.com/products/book-011",
    },
    {
        "id": "book-012", "name": "The Last Signal", "brand": "PageTurn Press",
        "category": "books", "subcategory": "fiction", "sku": "PT-TLS-PB",
        "description": "A post-apocalyptic thriller about the last working AI after the collapse.",
        "current_price": 13.99, "original_price": 16.99,
        "rating": 4.5, "review_count": 6200, "in_stock": True, "quantity": 390,
        "warehouse_location": "WH-EAST-A",
        "tags": ["fiction", "thriller", "post-apocalyptic", "ai"],
        "attributes": {"format": "Paperback", "pages": 368},
        "image_url": "https://cdn.example.com/products/book-012.jpg",
        "product_url": "https://store.example.com/products/book-012",
    },
]

# ---------------------------------------------------------------------------
# Trending signals (product_id -> {trend_score, price_change_7d, views_7d})
# ---------------------------------------------------------------------------
_TRENDING_SIGNALS: dict[str, dict] = {
    "clth-007": {"trend_score": 98.2, "price_change_7d": -7.5, "views_7d": 54000},
    "elec-001": {"trend_score": 94.1, "price_change_7d": -20.0, "views_7d": 48000},
    "home-018": {"trend_score": 92.7, "price_change_7d": -2.5, "views_7d": 42000},
    "book-005": {"trend_score": 91.3, "price_change_7d": 0.0, "views_7d": 38000},
    "elec-007": {"trend_score": 89.4, "price_change_7d": -6.7, "views_7d": 36000},
    "home-005": {"trend_score": 87.1, "price_change_7d": -12.5, "views_7d": 33000},
    "elec-018": {"trend_score": 85.6, "price_change_7d": -5.0, "views_7d": 29000},
    "book-010": {"trend_score": 83.2, "price_change_7d": 0.0, "views_7d": 27000},
    "home-010": {"trend_score": 80.9, "price_change_7d": -10.0, "views_7d": 24000},
    "elec-016": {"trend_score": 78.5, "price_change_7d": -8.3, "views_7d": 21000},
}

# ---------------------------------------------------------------------------
# Build indexed lookup
# ---------------------------------------------------------------------------

_BASE_DATE = datetime(2026, 3, 30)


def _build_price_history(product: dict) -> list[PricePoint]:
    """Generate 30-day price history with realistic fluctuations."""
    rng = random.Random(product["id"])  # deterministic per product
    points: list[PricePoint] = []
    price = product["original_price"]
    target = product["current_price"]
    # simple linear drift + noise over 30 days
    for i in range(30, -1, -1):
        day = _BASE_DATE - timedelta(days=i)
        progress = (30 - i) / 30
        base = product["original_price"] + (target - product["original_price"]) * progress
        noise = rng.uniform(-base * 0.03, base * 0.03)
        price = round(max(0.01, base + noise), 2)
        points.append(PricePoint(date=day.strftime("%Y-%m-%d"), price=price))
    return points


def _make_timestamps(product: dict) -> tuple[str, str]:
    rng = random.Random(product["id"] + "ts")
    days_old = rng.randint(30, 730)
    created = (_BASE_DATE - timedelta(days=days_old)).isoformat()
    updated = (_BASE_DATE - timedelta(hours=rng.randint(1, 72))).isoformat()
    return created, updated


def _build_product(raw: dict) -> Product:
    created, updated = _make_timestamps(raw)
    return Product(
        id=raw["id"],
        name=raw["name"],
        brand=raw["brand"],
        category=raw["category"],
        subcategory=raw["subcategory"],
        sku=raw["sku"],
        description=raw["description"],
        current_price=raw["current_price"],
        original_price=raw["original_price"],
        currency="USD",
        rating=raw["rating"],
        review_count=raw["review_count"],
        in_stock=raw["in_stock"],
        quantity=raw["quantity"],
        image_url=raw["image_url"],
        product_url=raw["product_url"],
        tags=raw.get("tags", []),
        attributes=raw.get("attributes", {}),
        created_at=created,
        updated_at=updated,
    )


# Eagerly build the full index at import time
_PRODUCTS: dict[str, Product] = {raw["id"]: _build_product(raw) for raw in _RAW_PRODUCTS}
_PRICE_HISTORY: dict[str, list[PricePoint]] = {
    raw["id"]: _build_price_history(raw) for raw in _RAW_PRODUCTS
}


# ---------------------------------------------------------------------------
# Public helpers
# ---------------------------------------------------------------------------

def get_all_products() -> list[Product]:
    return list(_PRODUCTS.values())


def get_product(product_id: str) -> Optional[Product]:
    return _PRODUCTS.get(product_id)


def get_price(product_id: str) -> Optional[PriceResponse]:
    p = _PRODUCTS.get(product_id)
    if not p:
        return None
    discount = round((p.original_price - p.current_price) / p.original_price * 100, 1)
    return PriceResponse(
        product_id=p.id,
        name=p.name,
        current_price=p.current_price,
        original_price=p.original_price,
        currency="USD",
        discount_percent=discount,
        in_stock=p.in_stock,
        last_updated=p.updated_at,
    )


def get_price_history(product_id: str) -> Optional[PriceHistoryResponse]:
    p = _PRODUCTS.get(product_id)
    if not p:
        return None
    history = _PRICE_HISTORY[product_id]
    prices = [pt.price for pt in history]
    min_p = min(prices)
    max_p = max(prices)
    avg_p = round(sum(prices) / len(prices), 2)
    # Simple trend: compare last 3 days to first 3 days
    if prices[-1] > prices[0] * 1.02:
        trend = "rising"
    elif prices[-1] < prices[0] * 0.98:
        trend = "falling"
    else:
        trend = "stable"
    return PriceHistoryResponse(
        product_id=p.id,
        name=p.name,
        currency="USD",
        history=history,
        min_price=min_p,
        max_price=max_p,
        avg_price=avg_p,
        price_trend=trend,
    )


def get_inventory(product_id: str) -> Optional[InventoryLevel]:
    p = _PRODUCTS.get(product_id)
    if not p:
        return None
    rng = random.Random(p.id + "inv")
    reserved = rng.randint(0, min(5, p.quantity)) if p.quantity > 0 else 0
    raw = next(r for r in _RAW_PRODUCTS if r["id"] == product_id)
    return InventoryLevel(
        product_id=p.id,
        sku=p.sku,
        in_stock=p.in_stock,
        quantity=p.quantity,
        warehouse_location=raw.get("warehouse_location", "WH-CENTRAL"),
        last_updated=p.updated_at,
        reserved=reserved,
        available=max(0, p.quantity - reserved),
    )


def get_trending(limit: int = 10) -> list[TrendingProduct]:
    results: list[TrendingProduct] = []
    for rank, (pid, signals) in enumerate(_TRENDING_SIGNALS.items(), start=1):
        p = _PRODUCTS.get(pid)
        if not p:
            continue
        results.append(
            TrendingProduct(
                rank=rank,
                product=ProductSummary(
                    id=p.id,
                    name=p.name,
                    brand=p.brand,
                    category=p.category,
                    current_price=p.current_price,
                    original_price=p.original_price,
                    currency="USD",
                    rating=p.rating,
                    review_count=p.review_count,
                    in_stock=p.in_stock,
                    image_url=p.image_url,
                    product_url=p.product_url,
                ),
                trend_score=signals["trend_score"],
                price_change_7d=signals["price_change_7d"],
                views_7d=signals["views_7d"],
            )
        )
    return results[:limit]


def get_categories() -> list[dict]:
    category_map: dict[str, dict] = {}
    for raw in _RAW_PRODUCTS:
        cat = raw["category"]
        sub = raw["subcategory"]
        if cat not in category_map:
            category_map[cat] = {"count": 0, "subs": set()}
        category_map[cat]["count"] += 1
        category_map[cat]["subs"].add(sub)
    return [
        {
            "name": cat.replace("_", " ").title(),
            "slug": cat,
            "product_count": info["count"],
            "subcategories": sorted(list(info["subs"])),
        }
        for cat, info in sorted(category_map.items())
    ]
