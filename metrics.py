from utils import read_csv, save_csv
import pandas as pd
from datetime import datetime




def run_metrics(silver_dir, output_dir):
fact = read_csv(silver_dir / 'fact_orders.csv')


metrics = {
    'total_vendas': fact['total_amount'].sum(),
    'num_pedidos': fact['order_id'].nunique(),
    'ticket_medio': fact['total_amount'].sum() / fact['order_id'].nunique()
}


df = pd.DataFrame(list(metrics.items()), columns=['metrica', 'valor'])
df['data_geracao'] = datetime.now()


save_csv(df, output_dir / 'metrics.csv')