from db import ENGINE

with ENGINE.begin() as conn:
    BRONZE_TESTS = conn.execute("""
    -- PKs obrigatórias
    SELECT * FROM bronze.customers WHERE customer_id IS NULL;
    SELECT * FROM bronze.products WHERE product_id IS NULL;
    SELECT * FROM bronze.orders WHERE order_id IS NULL;
    SELECT * FROM bronze.order_items
    WHERE order_id IS NULL OR product_id IS NULL;

    -- Duplicidade de chaves
    SELECT customer_id FROM bronze.customers
    GROUP BY customer_id HAVING COUNT(*) > 1;

    SELECT product_id FROM bronze.products
    GROUP BY product_id HAVING COUNT(*) > 1;

    SELECT order_id FROM bronze.orders
    GROUP BY order_id HAVING COUNT(*) > 1;
    """)

    SILVER_TESTS = conn.execute("""
        SELECT * FROM silver.dim_customers WHERE customer_id IS NULL;


        -- UNIQUE
        SELECT customer_id FROM silver.dim_customers
        GROUP BY customer_id HAVING COUNT(*) > 1;


        -- REFERENTIAL INTEGRITY
        SELECT f.order_id
        FROM silver.fact_orders f
        LEFT JOIN silver.dim_customers c
        ON f.dim_customer_key = c.dim_customer_key
        WHERE c.dim_customer_key IS NULL;
    """)

def _run_tests(tests, layer):
    with ENGINE.begin() as conn:
        for test in tests:
            if test.strip():
                result = conn.execute(test).fetchall()
                if result:
                    raise Exception(f"{layer} TEST FAILED:\n{test}")

def run_bronze_tests():
    _run_tests(BRONZE_TESTS, "BRONZE")

def run_silver_tests():
    _run_tests(SILVER_TESTS, "SILVER")