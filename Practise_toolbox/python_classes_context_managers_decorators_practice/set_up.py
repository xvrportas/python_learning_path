import csv

# Small coffee-shop menu used by the class, context-manager and capstone exercises
products = [
    {"name": "Espresso",   "price": 1.20, "stock": 50},
    {"name": "Latte",      "price": 3.50, "stock": 20},
    {"name": "Cappuccino", "price": 3.20, "stock": 25},
    {"name": "Croissant",  "price": 2.10, "stock": 0},
    {"name": "Muffin",     "price": 2.80, "stock": 12},
]

with open("products.csv", "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=["name", "price", "stock"])
    writer.writeheader()
    writer.writerows(products)

print("Setup complete: products.csv created.")
