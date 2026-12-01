import sqlite3

conn = sqlite3.connect("ecommerce.db")
cursor = conn.cursor()

cursor.execute("""
SELECT 
    products.product_name,
    SUM(products.price * order_items.quantity) AS total_revenue
FROM products
JOIN order_items
ON products.product_id = order_items.product_id
GROUP BY products.product_name
ORDER BY total_revenue DESC
""")

results = cursor.fetchall()

print("PRODUCT REVENUE ANALYSIS:")

for row in results:
    print(row)

conn.close()