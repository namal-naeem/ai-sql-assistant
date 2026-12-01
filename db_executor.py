
import sqlite3

def execute_sql(sql_query):

    # Allow SELECT queries only
    cleaned_query = sql_query.strip().rstrip(";").strip()

    if not cleaned_query.upper().startswith("SELECT"):
        return [], "Security Error: Only SELECT queries are allowed."

    conn = sqlite3.connect(
    "file:ecommerce.db?mode=ro",
    uri=True
    )

    try:
        # Execute query
        cursor = conn.cursor()
        cursor.execute(cleaned_query)

        results = cursor.fetchall()

        columns = [
            description[0]
            for description in cursor.description
        ] if cursor.description else []

        return columns, results

    except sqlite3.Error as e:
        return [], f"SQL Error: {e}"

    finally:
        conn.close()
