
import pandas as pd

from sql_generator import generate_sql
from db_executor import execute_sql

print("🤖 AI SQL ASSISTANT")
print("-------------------")

question = input("Ask a question about your e-commerce data: ")

# Generate SQL
sql_query = generate_sql(question)

print("\nGENERATED SQL:")
print(sql_query)

# Execute SQL
columns, results = execute_sql(sql_query)

# Display results
print("\nQUERY RESULTS:")

if isinstance(results, str):
    print(results)

elif results:
    df = pd.DataFrame(results, columns=columns)
    print(df.to_string(index=False))

else:
    print("No results found.")
