-- 1. Regional Revenue & Order Summary (JOIN + GROUP BY)
SELECT
    c.region,
    COUNT(DISTINCT o.order_id) AS total_orders,
    COUNT(*) AS line_items,
    SUM(o.quantity) AS total_units,
    ROUND(SUM(o.gross_amount), 2) AS gross_revenue,
    ROUND(AVG(o.gross_amount), 2) AS avg_line_amount
FROM orders_clean o
LEFT JOIN customers_clean c
    ON o.customer_id = c.customer_id
WHERE LOWER(TRIM(o.order_status)) NOT IN ('cancelled', 'returned')
  AND o.order_date IS NOT NULL
GROUP BY c.region
ORDER BY gross_revenue DESC;

-- 2. Category Performance & Cancellation/Return Counts (GROUP BY)
SELECT
    category,
    COUNT(*) AS line_items,
    SUM(quantity) AS total_units,
    ROUND(SUM(gross_amount), 2) AS total_gross_amount,
    ROUND(AVG(unit_price), 2) AS avg_unit_price,
    SUM(
        CASE
            WHEN LOWER(TRIM(order_status)) IN ('cancelled', 'returned') THEN 1
            ELSE 0
        END
    ) AS cancelled_or_returned_items
FROM orders_clean
GROUP BY category
ORDER BY total_gross_amount DESC;

-- 3. Monthly Revenue & Order Trend (GROUP BY)
SELECT
    strftime('%Y-%m', order_date) AS order_month,
    COUNT(DISTINCT order_id) AS total_orders,
    SUM(quantity) AS total_units,
    ROUND(SUM(gross_amount), 2) AS monthly_revenue,
    ROUND(AVG(gross_amount), 2) AS avg_order_line_value
FROM orders_clean
WHERE LOWER(TRIM(order_status)) NOT IN ('cancelled', 'returned')
  AND order_date IS NOT NULL
GROUP BY strftime('%Y-%m', order_date)
ORDER BY order_month;

-- 4. High-Value Repeat Customers (JOIN + GROUP BY + HAVING)
SELECT
    c.customer_id,
    c.region,
    COUNT(DISTINCT o.order_id) AS valid_orders,
    ROUND(SUM(o.gross_amount), 2) AS total_spend
FROM customers_clean c
INNER JOIN orders_clean o
    ON c.customer_id = o.customer_id
WHERE LOWER(TRIM(o.order_status)) NOT IN ('cancelled', 'returned')
  AND o.order_date IS NOT NULL
GROUP BY c.customer_id, c.region
HAVING COUNT(DISTINCT o.order_id) >= 3
ORDER BY total_spend DESC;

-- 5. Monthly Revenue with Cumulative Running Total & MoM Change (Window Functions)
WITH monthly_sales AS (
    SELECT
        strftime('%Y-%m', order_date) AS order_month,
        ROUND(SUM(gross_amount), 2) AS monthly_revenue,
        COUNT(DISTINCT order_id) AS total_orders
    FROM orders_clean
    WHERE LOWER(TRIM(order_status)) NOT IN ('cancelled', 'returned')
      AND order_date IS NOT NULL
    GROUP BY strftime('%Y-%m', order_date)
)
SELECT
    order_month,
    total_orders,
    monthly_revenue,
    ROUND(SUM(monthly_revenue) OVER (ORDER BY order_month ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW), 2) AS cumulative_revenue,
    ROUND(monthly_revenue - LAG(monthly_revenue) OVER (ORDER BY order_month), 2) AS mom_revenue_change
FROM monthly_sales
ORDER BY order_month;
