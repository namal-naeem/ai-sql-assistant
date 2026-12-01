DATABASE_SCHEMA = """
Database: ecommerce.db

Table: customers
- customer_id: INTEGER, primary key
- name: TEXT
- city: TEXT
- email: TEXT

Table: products
- product_id: INTEGER, primary key
- product_name: TEXT
- category: TEXT
- price: REAL

Table: orders
- order_id: INTEGER, primary key
- customer_id: INTEGER, foreign key referencing customers.customer_id
- order_date: TEXT

Table: order_items
- item_id: INTEGER, primary key
- order_id: INTEGER, foreign key referencing orders.order_id
- product_id: INTEGER, foreign key referencing products.product_id
- quantity: INTEGER

Relationships:
- orders.customer_id connects to customers.customer_id
- order_items.order_id connects to orders.order_id
- order_items.product_id connects to products.product_id

Revenue calculation:
- Revenue = products.price * order_items.quantity
- Total revenue for a product is calculated using SUM()
"""