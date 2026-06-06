import pandas as pd
import sqlite3

# Extract
df = pd.read_csv('../data/orders.csv')

# Rename columns
df = df.rename(columns={
    'total_bill': 'amount',
    'size': 'quantity'
})

# Create IDs
df['order_id'] = df.index
df['customer_id'] = df['day'] + "_" + df['time']

# Clean
df.drop_duplicates(inplace=True)
df.dropna(inplace=True)

# Load
conn = sqlite3.connect('../data/ecommerce.db')
df.to_sql('raw_orders', conn, if_exists='replace', index=False)

print("Data loaded successfully!")
