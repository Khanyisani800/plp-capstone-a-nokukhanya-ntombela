-- Track A Retail & E-Commerce Capstone: Analytical SQL Queries
-- Designed for SQLite / pandas.read_sql over cleaned customers & orders tables

-- 1. Monthly Revenue, Order Volume & Average Order Value (AOV)
SELECT
    strftime('%Y-%m', order_date) AS order_month,
    COUNT(DISTINCT order_id) AS total_orders,
    COUNT(*) AS line_items,
    ROUND(SUM(gross_amount), 2) AS total_revenue,
    ROUND(SUM(gross_amount) * 1.0 / COUNT(DISTINCT order_id), 2) AS avg_order_value
FROM orders_clean
WHERE LOWER(TRIM(order_status)) NOT IN ('cancelled', 'returned')
  AND order_date IS NOT NULL
GROUP BY strftime('%Y-%m', order_date)
ORDER BY order_month;

-- 2. Product Category Mix & Order Status Breakdown
SELECT
    category,
    COUNT(*) AS line_items,
    SUM(quantity) AS total_units,
    ROUND(SUM(gross_amount), 2) AS total_gross_amount,
    ROUND(AVG(unit_price), 2) AS avg_unit_price,
    SUM(CASE WHEN LOWER(TRIM(order_status)) IN ('cancelled', 'returned') THEN 1 ELSE 0 END) AS cancelled_or_returned_items
FROM orders_clean
GROUP BY category
ORDER BY total_gross_amount DESC;

-- 3. Regional Performance (Joined with Customers)
SELECT
    COALESCE(NULLIF(TRIM(c.region), ''), 'Unknown') AS region,
    COUNT(DISTINCT c.customer_id) AS customers_with_orders,
    COUNT(DISTINCT o.order_id) AS total_orders,
    ROUND(SUM(o.gross_amount), 2) AS total_gross_amount,
    ROUND(AVG(o.gross_amount), 2) AS avg_line_amount
FROM orders_clean o
LEFT JOIN customers_clean c
    ON o.customer_id = c.customer_id
GROUP BY COALESCE(NULLIF(TRIM(c.region), ''), 'Unknown')
ORDER BY total_gross_amount DESC;

-- 4. Customer Spend & Frequency Summary (Base for RFM & Segment Comparison)
SELECT
    c.customer_id,
    COALESCE(NULLIF(TRIM(c.region), ''), 'Unknown') AS region,
    c.signup_date,
    MAX(o.order_date) AS last_order_date,
    COUNT(DISTINCT o.order_id) AS order_count,
    ROUND(COALESCE(SUM(o.gross_amount), 0), 2) AS total_spend
FROM customers_clean c
LEFT JOIN orders_clean o
    ON c.customer_id = o.customer_id
GROUP BY c.customer_id, COALESCE(NULLIF(TRIM(c.region), ''), 'Unknown'), c.signup_date
ORDER BY total_spend DESC;
