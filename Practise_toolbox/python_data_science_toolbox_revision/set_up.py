import pandas as pd
import matplotlib.pyplot as plt

# Small dataset for basic CSV and DataFrame exercises
sales_data = {
    "OrderID": [101, 102, 103, 104, 105, 106, 107, 108],
    "Country": ["Portugal", "Spain", "Portugal", "France", "Spain", "Portugal", "France", "Spain"],
    "Year": [2021, 2021, 2022, 2021, 2022, 2023, 2022, 2023],
    "Total Population": [1000, 2000, 1100, 1500, 2100, 1200, 1600, 2200],
    "Urban population (% of total)": [60, 80, 65, 75, 82, 68, 78, 84],
    "Units": [2, 3, 1, 4, 2, 5, 3, 2],
    "UnitPrice": [100.0, 50.0, 120.0, 80.0, 60.0, 90.0, 75.0, 55.0]
}

df_setup = pd.DataFrame(sales_data)
df_setup.to_csv("population_sales.csv", index=False)

# Larger dataset for chunk-reading exercises
large_data = {
    "OrderID": range(1001, 1121),
    "Country": ["Portugal", "Spain", "France", "Germany"] * 30,
    "Year": [2021, 2022, 2023] * 40,
    "Units": [2, 4, 1, 3, 5, 2] * 20,
    "UnitPrice": [100.0, 50.0, 80.0, 120.0, 60.0, 90.0] * 20,
    "Discount": [0.0, 0.10, 0.05, 0.15, 0.0, 0.20] * 20
}

pd.DataFrame(large_data).to_csv("large_sales.csv", index=False)

print("Setup complete: population_sales.csv and large_sales.csv created.")