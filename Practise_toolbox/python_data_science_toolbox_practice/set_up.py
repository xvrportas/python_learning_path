import os
import pandas as pd
import numpy as np

# Create sample sales CSV file for chunking exercises
np.random.seed(42)
n_rows = 120

sample_data = {
    "order_id": [f"ORD-{1000 + i}" for i in range(n_rows)],
    "region": np.random.choice(["EMEA", "APAC", "LATAM", "NA"], size=n_rows),
    "category": np.random.choice(["Hardware", "Software", "Cloud", "Consulting"], size=n_rows),
    "units": np.random.randint(1, 25, size=n_rows),
    "unit_price": np.random.uniform(50.0, 1200.0, size=n_rows).round(2),
    "discount": np.random.choice([0.0, 0.05, 0.1, 0.15, 0.2], size=n_rows)
}

df_sample = pd.DataFrame(sample_data)
df_sample.to_csv("sales_stream.csv", index=False)
print("Environment ready: 'sales_stream.csv' created.")