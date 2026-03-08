import pandas as pd
import random
from datetime import datetime, timedelta

products = ["Laptop", "Mouse", "Keyboard", "Monitor", "Headphones"]
regions = ["North", "South", "East", "West"]

rows = []

start_date = datetime(2024, 1, 1)

for i in range(10000):

    date = start_date + timedelta(days=random.randint(0, 365))

    product = random.choice(products)

    region = random.choice(regions)

    quantity = random.randint(1, 10)

    price = random.randint(500, 50000)

    rows.append([date, product, region, quantity, price])

df = pd.DataFrame(rows, columns=["Date", "Product", "Region", "Quantity", "Price"])

df.to_csv("data/raw_sales.csv", index=False)

print("Large dataset generated successfully")