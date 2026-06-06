import pandas as pd
import sqlite3
import logging

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def run_pipeline():
    try:
        logging.info("Pipeline started")

        df = pd.read_csv('data/orders.csv')

        df = df.rename(columns={
            'total_bill': 'amount',
            'size': 'quantity'
        })

        df['order_id'] = df.index
        df['customer_id'] = df['day'] + "_" + df['time']

        df.drop_duplicates(inplace=True)
        df.dropna(inplace=True)

        conn = sqlite3.connect('data/ecommerce.db')
        df.to_sql('raw_orders', conn, if_exists='replace', index=False)

        logging.info("Data loaded successfully!")

    except Exception as e:
        logging.error(f"Error occurred: {e}")

if __name__ == "__main__":
    run_pipeline()