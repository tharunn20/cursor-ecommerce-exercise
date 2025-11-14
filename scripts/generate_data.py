"""Generate synthetic e-commerce CSV datasets for downstream exercises."""

from __future__ import annotations

import csv
import random
from dataclasses import dataclass, asdict
from datetime import datetime, timedelta
from pathlib import Path
from typing import List

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data"
RNG = random.Random(42)

CUSTOMER_COUNT = 100
PRODUCT_COUNT = 50
ORDER_COUNT = 250
REVIEW_COUNT = 150

LOYALTY_TIERS = ["Bronze", "Silver", "Gold", "Platinum"]
ORDER_STATUSES = ["pending", "processing", "shipped", "delivered", "refunded"]
PRODUCT_CATEGORIES = [
    "Electronics",
    "Home",
    "Beauty",
    "Outdoors",
    "Fitness",
    "Toys",
    "Books",
]
FIRST_NAMES = [
    "Alex",
    "Jordan",
    "Riley",
    "Taylor",
    "Morgan",
    "Casey",
    "Jamie",
    "Avery",
    "Parker",
    "Reese",
]
LAST_NAMES = [
    "Smith",
    "Johnson",
    "Lopez",
    "Patel",
    "Garcia",
    "Kim",
    "Davis",
    "Lee",
    "Brown",
    "Martinez",
]
ADJECTIVES = [
    "Ultra",
    "Smart",
    "Eco",
    "NextGen",
    "Prime",
    "Hyper",
    "Elite",
]
NOUNS = [
    "Speaker",
    "Blender",
    "Mat",
    "Lamp",
    "Drone",
    "Tracker",
    "Bottle",
    "Backpack",
    "Camera",
    "Cooker",
]


@dataclass
class Customer:
    customer_id: int
    full_name: str
    email: str
    loyalty_tier: str
    signup_date: str


@dataclass
class Product:
    product_id: int
    sku: str
    name: str
    category: str
    unit_price: float


@dataclass
class Order:
    order_id: int
    customer_id: int
    order_date: str
    status: str
    subtotal: float


@dataclass
class OrderItem:
    order_item_id: int
    order_id: int
    product_id: int
    quantity: int
    line_total: float


@dataclass
class Review:
    review_id: int
    product_id: int
    customer_id: int
    rating: int
    headline: str
    review_date: str


def random_name() -> str:
    return f"{RNG.choice(FIRST_NAMES)} {RNG.choice(LAST_NAMES)}"


def random_phrase() -> str:
    return f"{RNG.choice(ADJECTIVES)} {RNG.choice(NOUNS)}"


def random_date(days_back: int) -> datetime:
    now = datetime.utcnow()
    offset = RNG.randint(0, days_back)
    return now - timedelta(days=offset)


def generate_customers() -> List[Customer]:
    customers: List[Customer] = []
    for cid in range(1, CUSTOMER_COUNT + 1):
        signup = random_date(720).date().isoformat()
        customers.append(
            Customer(
                customer_id=cid,
                full_name=random_name(),
                email=f"customer{cid}@example.com",
                loyalty_tier=RNG.choice(LOYALTY_TIERS),
                signup_date=signup,
            )
        )
    return customers


def generate_products() -> List[Product]:
    products: List[Product] = []
    for pid in range(1, PRODUCT_COUNT + 1):
        price = round(RNG.uniform(5, 400), 2)
        products.append(
            Product(
                product_id=pid,
                sku=f"SKU-{pid:05d}",
                name=random_phrase(),
                category=RNG.choice(PRODUCT_CATEGORIES),
                unit_price=price,
            )
        )
    return products


def generate_orders(customers: List[Customer], products: List[Product]) -> tuple[List[Order], List[OrderItem]]:
    orders: List[Order] = []
    order_items: List[OrderItem] = []
    order_item_id = 1

    for oid in range(1, ORDER_COUNT + 1):
        customer = RNG.choice(customers)
        order_dt = random_date(365)
        status = RNG.choices(
            ORDER_STATUSES, weights=[0.1, 0.2, 0.35, 0.3, 0.05], k=1
        )[0]

        subtotal = 0.0
        product_sample = RNG.sample(products, k=RNG.randint(1, 5))
        for product in product_sample:
            qty = RNG.randint(1, 3)
            line_total = round(product.unit_price * qty, 2)
            subtotal += line_total
            order_items.append(
                OrderItem(
                    order_item_id=order_item_id,
                    order_id=oid,
                    product_id=product.product_id,
                    quantity=qty,
                    line_total=line_total,
                )
            )
            order_item_id += 1

        orders.append(
            Order(
                order_id=oid,
                customer_id=customer.customer_id,
                order_date=order_dt.isoformat(),
                status=status,
                subtotal=round(subtotal, 2),
            )
        )

    return orders, order_items


def generate_reviews(customers: List[Customer], products: List[Product]) -> List[Review]:
    reviews: List[Review] = []
    for rid in range(1, REVIEW_COUNT + 1):
        product = RNG.choice(products)
        customer = RNG.choice(customers)
        signup_dt = datetime.fromisoformat(customer.signup_date)
        review_date = signup_dt + timedelta(days=RNG.randint(1, 400))

        reviews.append(
            Review(
                review_id=rid,
                product_id=product.product_id,
                customer_id=customer.customer_id,
                rating=RNG.randint(1, 5),
                headline=f"{RNG.choice(ADJECTIVES)} {RNG.choice(NOUNS)} rocks",
                review_date=review_date.date().isoformat(),
            )
        )
    return reviews


def write_csv(filename: str, rows: List[dataclass], fieldnames: list[str]) -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    path = DATA_DIR / filename
    with path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames)
        writer.writeheader()
        for row in rows:
            writer.writerow(asdict(row))
    print(f"Wrote {len(rows):>4} rows to {path.relative_to(PROJECT_ROOT)}")


def main() -> None:
    customers = generate_customers()
    products = generate_products()
    orders, order_items = generate_orders(customers, products)
    reviews = generate_reviews(customers, products)

    write_csv(
        "customers.csv",
        customers,
        ["customer_id", "full_name", "email", "loyalty_tier", "signup_date"],
    )
    write_csv(
        "products.csv",
        products,
        ["product_id", "sku", "name", "category", "unit_price"],
    )
    write_csv(
        "orders.csv",
        orders,
        ["order_id", "customer_id", "order_date", "status", "subtotal"],
    )
    write_csv(
        "order_items.csv",
        order_items,
        ["order_item_id", "order_id", "product_id", "quantity", "line_total"],
    )
    write_csv(
        "product_reviews.csv",
        reviews,
        [
            "review_id",
            "product_id",
            "customer_id",
            "rating",
            "headline",
            "review_date",
        ],
    )


if __name__ == "__main__":
    main()

