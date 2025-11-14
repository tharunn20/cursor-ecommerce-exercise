## Synthetic E-commerce Data Workflow

This project completes the Cursor exercise:

1. Generate synthetic e-commerce data (five CSV files).
2. Ingest the generated data into a SQLite database.
3. Produce a reusable SQL query that joins multiple tables for reporting.

Everything runs locally with plain Python scripts so it is easy to inspect or extend.

### Project Layout

- `prompts/` – ready-to-use prompts for Cursor/LLMs to regenerate the assets.
- `scripts/` – Python automation for data generation and SQLite ingestion.
- `data/` – auto-created folder that stores the CSV files and the SQLite database.
- `sql/` – curated SQL queries.

### Quickstart

1. `python3 scripts/generate_data.py`
2. `python3 scripts/ingest_sqlite.py`
3. `sqlite3 data/ecommerce.db < sql/customer_order_summary.sql`

### Notes

- CSV generation is deterministic by default (seed = 42) to simplify reviews.
- All scripts rely on standard library modules except `faker`.
- The prompts capture the intent of each exercise step so you can reproduce the code inside Cursor or any LLM IDE.

