### Prompt: Generate Synthetic E-commerce CSV Data

You are an assistant working inside Cursor. Produce a Python script called `scripts/generate_data.py` that does the following:

1. Uses the Python standard library (no third-party deps) to create deterministic synthetic data for five CSV files stored under `data/`:
   - `customers.csv` – columns: `customer_id`, `full_name`, `email`, `loyalty_tier`, `signup_date`.
   - `products.csv` – columns: `product_id`, `sku`, `name`, `category`, `unit_price`.
   - `orders.csv` – columns: `order_id`, `customer_id`, `order_date`, `status`, `subtotal`.
   - `order_items.csv` – columns: `order_item_id`, `order_id`, `product_id`, `quantity`, `line_total`.
   - `product_reviews.csv` – columns: `review_id`, `product_id`, `customer_id`, `rating`, `headline`, `review_date`.
2. Generates at least 100 customers, 50 products, 250 orders, 500 order items, and 150 reviews.
3. Keeps the random seed stable (e.g., `random.seed(42)` and `Faker.seed(42)`).
4. Ensures referential integrity among IDs across all files.
5. Avoids heavyweight dependencies—only `faker` outside of the standard library.
6. Can be executed with `python scripts/generate_data.py` and overwrites existing CSVs.

Document the script with docstrings and inline comments so future engineers can tweak the dataset easily.

