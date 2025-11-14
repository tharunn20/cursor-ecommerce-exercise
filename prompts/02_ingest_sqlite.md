### Prompt: Ingest CSVs into SQLite

Inside Cursor, create `scripts/ingest_sqlite.py` with these requirements:

1. Read the five CSV files generated earlier (`data/*.csv`).
2. Build a SQLite database file at `data/ecommerce.db`. Drop and recreate tables on every run.
3. Use clear schemas with proper types:
   - `customers (customer_id INTEGER PRIMARY KEY, full_name TEXT, email TEXT UNIQUE, loyalty_tier TEXT, signup_date TEXT)`
   - `products (product_id INTEGER PRIMARY KEY, sku TEXT UNIQUE, name TEXT, category TEXT, unit_price REAL)`
   - `orders (order_id INTEGER PRIMARY KEY, customer_id INTEGER, order_date TEXT, status TEXT, subtotal REAL)`
   - `order_items (order_item_id INTEGER PRIMARY KEY, order_id INTEGER, product_id INTEGER, quantity INTEGER, line_total REAL)`
   - `product_reviews (review_id INTEGER PRIMARY KEY, product_id INTEGER, customer_id INTEGER, rating INTEGER, headline TEXT, review_date TEXT)`
4. Use `sqlite3` from the standard library plus `csv` to stream rows efficiently.
5. Wrap inserts in transactions and provide simple logging so progress is visible.
6. When finished, print the row counts from each table to confirm ingestion.

The script should be runnable via `python scripts/ingest_sqlite.py` immediately after data generation.

