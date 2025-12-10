import sqlite3
import csv
import os

print("Starting SQLite ingestion...")

DB_NAME = "ecommerce.db"

print("Current directory:", os.getcwd())

if os.path.exists(DB_NAME):
    print("Old database found, deleting it")
    os.remove(DB_NAME)

conn = sqlite3.connect(DB_NAME)
cur = conn.cursor()

cur.executescript("""
CREATE TABLE customers (
    customer_id INTEGER PRIMARY KEY,
    first_name TEXT,
    last_name TEXT,
    email TEXT,
    created_at TEXT
);

CREATE TABLE products (
    product_id INTEGER PRIMARY KEY,
    name TEXT,
    category TEXT,
    price REAL
);

CREATE TABLE orders (
    order_id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    order_date TEXT,
    status TEXT
);

CREATE TABLE order_items (
    order_item_id INTEGER PRIMARY KEY,
    order_id INTEGER,
    product_id INTEGER,
    quantity INTEGER,
    unit_price REAL
);

CREATE TABLE payments (
    payment_id INTEGER PRIMARY KEY,
    order_id INTEGER,
    payment_method TEXT,
    amount REAL,
    payment_date TEXT,
    status TEXT
);
""")

def load_csv(file, table):
    print(f"Loading {file} into {table}")
    with open(file, newline='', encoding="utf-8") as f:
        reader = csv.reader(f)
        headers = next(reader)
        placeholders = ",".join(["?"] * len(headers))
        sql = f"INSERT INTO {table} VALUES ({placeholders})"
        cur.executemany(sql, reader)

load_csv("customers.csv", "customers")
load_csv("products.csv", "products")
load_csv("orders.csv", "orders")
load_csv("order_items.csv", "order_items")
load_csv("payments.csv", "payments")

conn.commit()
conn.close()

print("✅ Database created successfully:", DB_NAME)
