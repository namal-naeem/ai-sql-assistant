import sqlite3

conn = sqlite3.connect("ecommerce.db")
cursor = conn.cursor()

# Enable foreign key checking
cursor.execute("PRAGMA foreign_keys = ON")

# Insert customers
customers = [
    ("Ali", "Lahore", "ali@gmail.com"),
    ("Sara", "Karachi", "sara@gmail.com"),
    ("Ahmed", "Islamabad", "ahmed@gmail.com"),
    ("Hina", "Lahore", "hina@gmail.com"),
    ("Usman", "Faisalabad", "usman@gmail.com"),
    ("Ayesha", "Karachi", "ayesha@gmail.com"),
    ("Bilal", "Lahore", "bilal@gmail.com"),
    ("Zara", "Islamabad", "zara@gmail.com"),
]

cursor.executemany("""
INSERT INTO customers (name, city, email)
VALUES (?, ?, ?)
""", customers)

# Insert products
products = [
    ("Laptop", "Electronics", 120000),
    ("Mouse", "Electronics", 2500),
    ("Keyboard", "Electronics", 4500),
    ("Headphones", "Electronics", 8000),
    ("Smartphone", "Electronics", 95000),
    ("Chair", "Furniture", 18000),
    ("Desk", "Furniture", 25000),
    ("Monitor", "Electronics", 35000),
]

cursor.executemany("""
INSERT INTO products (product_name, category, price)
VALUES (?, ?, ?)
""", products)

# Insert orders
orders = [
    (1, "2026-11-20"),
    (2, "2026-11-21"),
    (3, "2026-11-22"),
    (1, "2026-11-23"),
    (4, "2026-11-24"),
    (5, "2026-11-25"),
    (6, "2026-11-26"),
    (7, "2026-11-27"),
    (2, "2026-11-28"),
    (8, "2026-11-29"),
    (3, "2026-11-30"),
    (4, "2026-12-01"),
]

cursor.executemany("""
INSERT INTO orders (customer_id, order_date)
VALUES (?, ?)
""", orders)

# Insert order items
order_items = [
    (1, 1, 1),
    (1, 2, 2),
    (2, 5, 1),
    (2, 4, 1),
    (3, 3, 2),
    (3, 8, 1),
    (4, 4, 2),
    (5, 6, 1),
    (5, 3, 1),
    (6, 5, 2),
    (7, 7, 1),
    (7, 2, 2),
    (8, 8, 1),
    (9, 1, 1),
    (9, 4, 1),
    (10, 6, 2),
    (11, 3, 1),
    (11, 2, 1),
    (12, 5, 1),
    (12, 8, 2),
]

cursor.executemany("""
INSERT INTO order_items (order_id, product_id, quantity)
VALUES (?, ?, ?)
""", order_items)

conn.commit()
conn.close()

print("E-commerce data inserted successfully!")
