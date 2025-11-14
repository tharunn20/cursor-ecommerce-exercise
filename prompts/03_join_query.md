### Prompt: Build Joined SQL Report

Author a SQL script (`sql/customer_order_summary.sql`) that targets the `data/ecommerce.db` database and:

1. Joins `customers`, `orders`, `order_items`, and `products`.
2. Aggregates per customer:
   - `orders_placed` (count distinct orders),
   - `items_purchased` (sum of quantities),
   - `lifetime_value` (sum of `order_items.line_total`),
   - `avg_order_value` (average subtotal per order).
3. Includes the customer's loyalty tier and filters to customers with at least 3 orders AND lifetime value over 200.
4. Orders the result by `lifetime_value` descending and limits to the top 25 customers.
5. Adds a final row that computes the grand totals for the same metrics using `GROUP BY ROLLUP` or a `UNION ALL`.

Ensure the SQL works with SQLite syntax specifically.

