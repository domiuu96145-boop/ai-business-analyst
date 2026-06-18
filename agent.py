from database import load_csv, save_to_sqlite, get_schema, execute_sql
from llm_engine import generate_sql, generate_business_insight

def prepare_database(data_source):
    if data_source.endswith(".csv"):
        df = load_csv(data_source)
        db_path = "database/data.db"
        save_to_sqlite(df, data_source, db_path)
        return db_path
    elif data_source.endswith(".db"):
        return data_source
    else:
        raise ValueError(f"Unsupported file type: {data_source}")

def ask(question, data_source="database/northwind.db"):
    db_path = prepare_database(data_source)
    schema = get_schema(db_path=db_path)
    sql = generate_sql(schema, question)
    result = execute_sql(sql, db_path=db_path)
    insight = generate_business_insight(question, result)
    return sql, result, insight

