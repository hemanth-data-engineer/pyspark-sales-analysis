import csv
import random
from datetime import date, timedelta

random.seed(42)

products = [
    ("Laptop", "Electronics", 55000),
    ("Mobile", "Electronics", 25000),
    ("Headphones", "Electronics", 3000),
    ("Shoes", "Fashion", 2500),
    ("T-Shirt", "Fashion", 999),
    ("Watch", "Fashion", 4999),
    ("Rice", "Grocery", 1200),
    ("Oil", "Grocery", 180),
    ("Milk", "Grocery", 60),
    ("Sofa", "Furniture", 35000),
    ("Chair", "Furniture", 7000),
    ("Table", "Furniture", 12000),
]

regions = ["Hyderabad", "Bangalore", "Chennai", "Mumbai", "Delhi"]
start_date = date(2025, 1, 1)

with open("sales.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["order_id", "order_date", "product", "category", "region", "quantity", "price"])

    for order_id in range(1, 100001):
        product, category, price = random.choice(products)
        order_date = start_date + timedelta(days=random.randint(0, 364))
        region = random.choice(regions)
        quantity = random.randint(1, 5)

        if order_id % 10000 == 0:
            region = ""

        writer.writerow([order_id, order_date, product, category, region, quantity, price])

print("sales.csv created with 100000 rows")
