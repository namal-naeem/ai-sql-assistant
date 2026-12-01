
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

from schema_info import DATABASE_SCHEMA

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite"
)

def generate_sql(question):

    prompt = f"""
You are an SQL expert and data analyst.

You are working with a SQLite database.

DATABASE SCHEMA:
{DATABASE_SCHEMA}

RULES:
- Generate SQLite-compatible SQL only.
- Only generate SELECT queries.
- Never generate INSERT, UPDATE, DELETE, DROP,
  ALTER, CREATE or other modifying commands.
- Do not invent tables or columns.
- Return only the SQL query.
- Do not use markdown code fences.

USER QUESTION:
{question}
"""

    response = llm.invoke(prompt)

    return response.text.strip()
