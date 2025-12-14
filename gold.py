from db import ENGINE

def run_gold():
with ENGINE.begin() as conn:
conn.execute("""
    CREATE SCHEMA IF NOT EXISTS gold;


    DROP TABLE IF EXISTS gold.sales_daily;
    CREATE TABLE gold.sales_daily AS
    SELECT
        CURRENT_DATE AS date,
        SUM(total_amount) AS total_sales,
        COUNT(DISTINCT order_id) AS total_orders
    FROM silver.fact_orders;

    DROP TABLE IF EXISTS gold.sales_by_product;
    CREATE TABLE gold.sales_by_product AS
    SELECT
        dp.product_name,
        SUM(f.quantity) AS total_quantity,
        SUM(f.total_amount) AS total_revenue
    FROM silver.fact_orders f
    JOIN silver.dim_products dp
    ON f.dim_product_key = dp.dim_product_key
    GROUP BY dp.product_name;
""")