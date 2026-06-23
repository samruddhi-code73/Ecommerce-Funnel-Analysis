# Generate realistic e-commerce data (save as sales_data.csv)
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

np.random.seed(42)
n_orders = 10000

data = {
    'order_id': range(1, n_orders+1),
    'user_id': np.random.randint(1000, 5000, n_orders),
    'timestamp': pd.date_range('2025-10-01', periods=n_orders, freq='5min'),
    'step': np.random.choice(['homepage', 'product', 'cart', 'checkout', 'purchase'], n_orders, p=[0.3,0.25,0.25,0.15,0.05]),
    'revenue': np.random.lognormal(6, 1, n_orders).round(2),  # ₹300 avg
    'device': np.random.choice(['mobile', 'desktop'], n_orders, p=[0.65,0.35])
}

df = pd.DataFrame(data)
df.to_csv('ecommerce_funnel.csv', index=False)
print("Data generated: 10K orders ready!")
