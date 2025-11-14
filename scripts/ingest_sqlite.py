"""Load generated CSV files into a SQLite database."""

from __future__ import annotations

import csv
import sqlite3
from pathlib import Path
from typing import Iterable, Sequence

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data"
DB_PATH = DATA_DIR / "ecommerce.db"


TABLE_DEFINITIONS = {
    "customers": """
        CREATE TABLE customers (
            customer_id INTEGER PRIMARY KEY,
            full_name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            loyalty_tier TEXT NOT NULL,
            signup_date TEXT NOT NULL
        );
    """,
    "products": """
        CREATE TABLE products (
            product_id INTEGER PRIMARY KEY,
            sku TEXT NOT NULL UNIQUE,
            name TEXT NOT NULL,
            category TEXT NOT NULL,
            unit_price REAL NOT NULL
        );
    """,
    "orders": """
        CREATE TABLE orders (
            order_id INTEGER PRIMARY KEY,
            customer_id INTEGER NOT NULL,
            order_date TEXT NOT NULL,
            status TEXT NOT NULL,
            subtotal REAL NOT NULL
        );
    """,
    "order_items": """
        CREATE TABLE order_items (
            order_item_id INTEGER PRIMARY KEY,
            order_id INTEGER NOT NULL,
            product_id INTEGER NOT NULL,
            quantity INTEGER NOT NULL,
            line_total REAL NOT NULL
        );
    """,
    "product_reviews": """
        CREATE TABLE product_reviews (
            review_id INTEGER PRIMARY KEY,
            product_id INTEGER NOT NULL,
            customer_id INTEGER NOT NULL,
            rating INTEGER NOT NULL,
            headline TEXT NOT NULL,
            review_date TEXT NOT NULL
        );
    """,
}

CSV_CONFIG = {
    "customers": (["customer_id", "full_name", "email", "loyalty_tier", "signup_date"], {}),
    "products": (["product_id", "sku", "name", "category", "unit_price"], {"unit_price": float}),
    "orders": (
        ["order_id", "customer_id", "order_date", "status", "subtotal"],
        {"subtotal": float},
    ),
    "order_items": (
        ["order_item_id", "order_id", "product_id", "quantity", "line_total"],
        {"quantity": int, "line_total": float},
    ),
    "product_reviews": (
        ["review_id", "product_id", "customer_id", "rating", "headline", "review_date"],
        {"rating": int},
    ),
}

TABLE_ORDER = [
    "customers",
    "products",
    "orders",
    "order_items",
    "product_reviews",
]


def load_rows(filename: str, converters: dict[str, callable]) -> Iterable[Sequence]:
    path = DATA_DIR / f"{filename}.csv"
    with path.open("r", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        for row in reader:
            for column, conv in converters.items():
                row[column] = conv(row[column])
            yield tuple(row[field] for field in reader.fieldnames or [])


def reset_database(conn: sqlite3.Connection) -> None:
    cursor = conn.cursor()
    cursor.execute("PRAGMA foreign_keys = OFF;")
    for table in TABLE_ORDER[::-1]:
        cursor.execute(f"DROP TABLE IF EXISTS {table};")
    for table in TABLE_ORDER:
        cursor.execute(TABLE_DEFINITIONS[table])
    conn.commit()


def bulk_insert(conn: sqlite3.Connection, table: str, rows: Iterable[Sequence], columns: list[str]) -> int:
    placeholder = ",".join(["?"] * len(columns))
    sql = f"INSERT INTO {table} ({','.join(columns)}) VALUES ({placeholder})"
    cursor = conn.cursor()
    cursor.executemany(sql, rows)
    conn.commit()
    return cursor.rowcount


def main() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    if DB_PATH.exists():
        DB_PATH.unlink()

    with sqlite3.connect(DB_PATH) as conn:
        reset_database(conn)
        for table in TABLE_ORDER:
            columns, converters = CSV_CONFIG[table]
            rows = list(load_rows(table, converters))
            inserted = bulk_insert(conn, table, rows, columns)
            print(f"Loaded {inserted:>4} rows into {table}")

        cursor = conn.cursor()
        for table in TABLE_ORDER:
            cursor.execute(f"SELECT COUNT(*) FROM {table}")
            count = cursor.fetchone()[0]
            print(f"{table:15s}: {count:>4}")


if __name__ == "__main__":
    main()

