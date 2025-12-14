import pandas as pd
from pathlib import Path
from db import ENGINE


TABLES = [
    'customers',
    'products',
    'orders',
    'order_items'
]

def load_csv_to_bronze(batch_path: Path):
    for table in TABLES:
        df = pd.read_csv(batch_path / f"{table}.csv")
        df.to_sql(
            name=f"bronze_{table}",
            con=ENGINE,
            schema='bronze',
            if_exists='replace',
            index=False
        )