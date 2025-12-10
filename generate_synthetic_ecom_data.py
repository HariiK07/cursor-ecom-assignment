# generate_synthetic_ecom_data.py
import csv
import random
from datetime import datetime, timedelta

random.seed(42)

NUM_CUSTOMERS = 200
NUM_PRODUCTS = 100
NUM_ORDERS = 600

def random_date(start, end):
    return start + timedelta(days=random.randint(0, (end - start).days))

first_names = ["Hari","Amit","Neha","Ravi","Priya","Kiran","Pooja","Vijay","Anita","Suresh"]
last_names = ["Sharma","Reddy","Iyer","Patel","Singh","Gupta","Naidu","Khan","Nair","Das"]
categories = ["Electronics","Books","Clothing","Home","Toys","Groceries"]

products = []
customers = []
orders = []
order_items = []
payments = []

start = datetime(2022,1,1)
end = datetime(2024,12,31)

for i in range(1,201):
    customers.append([i, random.choice(first_names), random.choice(last_names),
                     f"user{i}@example.com", random_date(start,end).date()])

for i in range(1,101):
    products.append([i,f"Product {i}",random.choice(categories),round(random.uniform(100,5000),2)])

oid = 1
oiid = 1
pid = 1

for _ in range(600):
    cid = random.randint(1,200)
    date = random_date(start,end)
    orders.append([oid,cid,date.date(),"DELIVERED"])
    total = 0

    for _ in range(random.randint(1,4)):
        p = random.choice(products)
        qty = random.randint(1,3)
        total += qty * p[3]
        order_items.append([oiid,oid,p[0],qty,p[3]])
        oiid += 1

    payments.append([pid,oid,"CARD",round(total,2),date.date(),"PAID"])
    pid += 1
    oid += 1

def write(name, headers, rows):
    with open(name,"w",newline="") as f:
        w = csv.writer(f)
        w.writerow(headers)
        w.writerows(rows)

write("customers.csv",["customer_id","first_name","last_name","email","created_at"],customers)
write("products.csv",["product_id","name","category","price"],products)
write("orders.csv",["order_id","customer_id","order_date","status"],orders)
write("order_items.csv",["order_item_id","order_id","product_id","quantity","unit_price"],order_items)
write("payments.csv",["payment_id","order_id","payment_method","amount","payment_date","status"],payments)

print("CSV files generated successfully")
