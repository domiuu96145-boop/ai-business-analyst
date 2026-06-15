import os
from datetime import date
from llm_engine import generate_sql, generate_business_insight
from database import get_schema, execute_sql

DB_PATH = "database/northwind.db"
db_name = os.path.splitext(os.path.basename(DB_PATH))[0]
output_filename = f"{date.today()}-{db_name}-output.txt"
output_path = os.path.join("output", output_filename)
os.makedirs("output", exist_ok=True)

question = "找出消费金额高于所有客户平均消费的客户。"

schema = get_schema(db_path=DB_PATH)
sql = generate_sql(schema, question)
print("Generated SQL:")
print(sql)

result = execute_sql(sql, db_path=DB_PATH)
print("\nQuery Result:")
print(result)

insight = generate_business_insight(question, result)
print("\nBusiness Insight:")
print(insight)

with open(output_path, "w", encoding="utf-8") as f:
    f.write(f"Question: {question}\n\n")
    f.write(f"SQL:\n{sql}\n\n")
    f.write(f"Result:\n{result.to_string(index=False)}\n\n")
    f.write(f"Insight:\n{insight}\n")

print(f"\nOutput saved to: {output_path}")