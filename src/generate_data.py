
import pandas as pd
import random
from datetime import datetime, timedelta

random.seed(42)

number_of_records = 100000

products = {
    "Laptop": ("Electronics", 55000),
    "Mouse": ("Accessories", 500),
    "Keyboard": ("Accessories", 1200),
    "Monitor": ("Electronics", 12000),
    "Headphones": ("Accessories", 2000),
    "Tablet": ("Electronics", 25000),
    "Printer": ("Electronics", 15000)
}

regions = ["North", "South", "East", "West"]

orders = []

for i in range(number_of_records):

    product = random.choice(list(products.keys()))
    category, unit_price = products[product]

    quantity = random.randint(1, 5)

    order_date = datetime(2026, 1, 1) + timedelta(
        days=random.randint(0, 364)
    )

    orders.append({
        "order_id": 20000 + i,
        "order_date": order_date.strftime("%Y-%m-%d"),
        "customer_id": f"C{1000 + i}",
        "product": product,
        "category": category,
        "quantity": quantity,
        "unit_price": unit_price,
        "region": random.choice(regions)
    })

df = pd.DataFrame(orders)

df.to_csv(
    "data/raw/retail_orders_large.csv",
    index=False
)

print("Synthetic dataset generated successfully!")
print(f"Total records: {len(df)}")
print("Output: data/raw/retail_orders_large.csv")
