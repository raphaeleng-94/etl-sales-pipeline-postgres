from db import ENGINE

def run_silver():
    with ENGINE.begin() as conn:
    conn.execute("""
    CREATE SCHEMA IF NOT EXISTS silver;

    DROP TABLE IF EXISTS silver.dim_customers;
    CREATE TABLE silver.dim_customers AS
    SELECT DISTINCT
        customer_id,
        UPPER(state) AS state,
        CASE gender
        WHEN 'male' THEN 'M'
        WHEN 'fem' THEN 'F'
        ELSE 'U'
        END AS gender,
        updated_at,
        ROW_NUMBER() OVER (ORDER BY customer_id) AS dim_customer_key
    FROM bronze.customers
    WHERE is_deleted = false;


    DROP TABLE IF EXISTS silver.dim_products;
    CREATE TABLE silver.dim_products AS
    SELECT DISTINCT
        product_id,
        product_name,
        category_id,
        list_price::numeric,
        ROW_NUMBER() OVER (ORDER BY product_id) AS dim_product_key
    FROM bronze.products
    WHERE is_deleted = false;


    DROP TABLE IF EXISTS silver.fact_orders;
    CREATE TABLE silver.fact_orders AS
    SELECT
        o.order_id,
        dc.dim_customer_key,
        dp.dim_product_key,
        oi.quantity,
        dp.list_price,
        (oi.quantity * dp.list_price) AS total_amount
    FROM bronze.orders o
    JOIN bronze.order_items oi ON o.order_id = oi.order_id
    JOIN silver.dim_customers dc ON o.customer_id = dc.customer_id
    JOIN silver.dim_products dp ON oi.product_id = dp.product_id;
    """)