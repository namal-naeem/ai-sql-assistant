
import streamlit as st
import pandas as pd

from sql_generator import generate_sql
from db_executor import execute_sql

st.set_page_config(
    page_title="AI SQL Assistant",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AI SQL Assistant")
st.write("Ask questions about your e-commerce database using natural language.")

question = st.text_input(
    "Enter your question:",
    placeholder="Which product generated the highest revenue?"
)

if st.button("Ask AI"):

    if question.strip():

        with st.spinner("Gemini is analyzing your question..."):

            try:
                # Generate SQL
                sql_query = generate_sql(question)

                st.subheader("Generated SQL")
                st.code(sql_query, language="sql")

                # Execute SQL
                columns, results = execute_sql(sql_query)

                if isinstance(results, str):
                    st.error(results)

                elif results:
                    st.subheader("Query Results")

                    df = pd.DataFrame(results, columns=columns)

                    st.dataframe(
                        df,
                        use_container_width=True,
                        hide_index=True
                    )

                    # Revenue chart
                    if "total_revenue" in df.columns:
                        st.subheader("📊 Revenue Analysis")

                        chart_data = df.set_index("product_name")

                        st.bar_chart(chart_data["total_revenue"])

                else:
                    st.info("No results found.")

            except Exception as e:
                st.error(f"Something went wrong: {e}")

    else:
        st.warning("Please enter a question.")

st.divider()
st.caption("Powered by Gemini, LangChain, Python, SQLite and Pandas")
