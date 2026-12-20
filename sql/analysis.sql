-- 1. Display all retail orders
SELECT *
FROM retail_orders;

-- 2. Calculate total revenue
SELECT SUM(total_amount) AS total_revenue
FROM retail_orders;

-- 3. Calculate revenue by product
SELECT
    product,
    SUM(total_amount) AS product_revenue
FROM retail_orders
GROUP BY product
ORDER BY product_revenue DESC;

-- 4. Calculate revenue by region
SELECT
    region,
    SUM(total_amount) AS regional_revenue
FROM retail_orders
GROUP BY region
ORDER BY regional_revenue DESC;

-- 5. Find the highest revenue region
SELECT
    region,
    SUM(total_amount) AS total_revenue
FROM retail_orders
GROUP BY region
ORDER BY total_revenue DESC
LIMIT 1;