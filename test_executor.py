
from db_executor import execute_sql

# Test 1: Safe SELECT query
print("TEST 1: SELECT query")

columns, results = execute_sql(
    "SELECT product_name, price FROM products"
)

print("Columns:", columns)
print("Results:", results)


# Test 2: Dangerous DELETE query
print("\nTEST 2: DELETE query")

columns, results = execute_sql(
    "DELETE FROM products"
)

print("Result:", results)
