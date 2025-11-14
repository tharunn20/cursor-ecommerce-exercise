WITH customer_metrics AS (
    SELECT
        c.customer_id,
        c.full_name,
        c.loyalty_tier,
        COUNT(DISTINCT o.order_id) AS orders_placed,
        SUM(oi.quantity) AS items_purchased,
        SUM(oi.line_total) AS lifetime_value,
        AVG(o.subtotal) AS avg_order_value
    FROM customers c
    JOIN orders o ON o.customer_id = c.customer_id
    JOIN order_items oi ON oi.order_id = o.order_id
    JOIN products p ON p.product_id = oi.product_id
    GROUP BY c.customer_id
    HAVING orders_placed >= 3 AND lifetime_value > 200
)
SELECT
    full_name,
    loyalty_tier,
    orders_placed,
    items_purchased,
    ROUND(lifetime_value, 2) AS lifetime_value,
    ROUND(avg_order_value, 2) AS avg_order_value
FROM customer_metrics
ORDER BY lifetime_value DESC
LIMIT 25
UNION ALL
SELECT
    'TOTAL' AS full_name,
    '-' AS loyalty_tier,
    SUM(orders_placed),
    SUM(items_purchased),
    ROUND(SUM(lifetime_value), 2),
    ROUND(AVG(avg_order_value), 2)
FROM customer_metrics;

