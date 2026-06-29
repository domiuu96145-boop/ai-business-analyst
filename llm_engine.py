import os
from dotenv import load_dotenv
from openai import OpenAI


load_dotenv()

def call_llm(prompt):
    client = OpenAI(
        api_key=os.getenv("DEEPSEEK_API_KEY"),
        base_url="https://api.deepseek.com"
    )
    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0
    )
    return response.choices[0].message.content.strip()

def load_prompt(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        return file.read()


def generate_sql(schema, question):
    template = load_prompt("prompts/sql_prompt.txt")

    prompt = template.format(
        schema=schema,
        question=question
    )

    raw = call_llm(prompt)
    sql = raw.replace("```sql", "").replace("```", "").strip()
    return sql


def generate_business_insight(question, result):
    result_str = result.to_string(index=False)
    template = load_prompt("prompts/insight_prompt.txt")

    prompt = template.format(
        question=question,
        result=result_str
    )
    return call_llm(prompt)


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

    insight = generate_business_insight(question, result)
    print("\nBusiness Insight:")
    print(insight)