import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com"
)
def ask_deepseek(prompt):
    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )
    return response.choices[0].message.content

def generate_sql(schema, question):
    prompt = f"""
You are a SQL expert.

Given the database schema below, generate a valid SQLite SQL query.

Database schema:
{schema}

User question:
{question}

Rules:
- Return SQL only.
- Do not explain.
- Do not use markdown.
"""

    return ask_deepseek(prompt)

if __name__ == "__main__":
    from database import get_schema, execute_sql

    question = "Which region has the highest total revenue?"

    schema = get_schema()

    sql_query = generate_sql(schema, question)
    print("Generated SQL:")
    print(sql_query)

    result = execute_sql(sql_query)

    print("\nQuery Result:")
    print(result)