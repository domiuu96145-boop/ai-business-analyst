from database import load_csv, save_to_sqlite, get_schema, execute_sql
from llm_engine import generate_sql, generate_business_insight

def prepare_database(data_source):
    if data_source.endswith(".csv"):
        import tempfile
        df = load_csv(data_source)
        tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".db")
        tmp.close()
        save_to_sqlite(df, data_source, tmp.name)
        return tmp.name
    elif data_source.endswith(".db") or data_source.endswith(".sqlite"):
        return data_source
    else:
        raise ValueError(f"Unsupported file type: {data_source}")

def ask(question, data_source="database/northwind.db"):
    db_path = prepare_database(data_source)
    schema = get_schema(db_path=db_path)

    sql = generate_sql(schema, question)
    if not sql:
        return "", None, "无法生成 SQL语句，请换一种问法。"

    result = execute_sql(sql, db_path=db_path)
    if result is None:
        return sql, None, "SQL语句 执行失败，请换一种问法。"

    if result.empty:
        return sql, result, "查询结果为空，请尝试调整问题。"

    insight = generate_business_insight(question, result)
    return sql, result, insight