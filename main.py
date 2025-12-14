from pathlib import Path
from bronze import load_csv_to_bronze
from quality import run_bronze_tests, run_silver_tests
from silver import run_silver
from gold import run_gold

BATCH = Path("batches/2025-12-01")

load_csv_to_bronze(BATCH)
run_bronze_tests()

run_silver()
run_silver_tests()

run_gold()

print("ETL executado com sucesso")