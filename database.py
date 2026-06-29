# importing the necessary libraries
import pandas as pd
import sqlite3
from pathlib import Path

# read the csv and transform it into a database
def load_csv(csv_file):
    df = pd.read_csv(csv_file)
    df.columns = df.columns.str.strip()
    return df

# get the table name from the csv file name
def get_table_name(csv_file):
    file = Path(csv_file)
    return file.stem

# create save to sqlite database
def save_to_sqlite(df, csv_file, db_path="database/data.db"):
    table_name = get_table_name(csv_file)
    conn = sqlite3.connect(db_path)
    df.to_sql(table_name, conn, if_exists='replace', index=False)
    conn.close()

# preview the table in the database
def preview_table(table_name, db_path="database/data.db"):
    conn = sqlite3.connect(db_path)
    df = pd.read_sql(f"SELECT * FROM {table_name} LIMIT 5", conn)
    conn.close()
    return df

# get database schema
def get_schema(db_path="database/data.db"):
    conn = sqlite3.connect(db_path)
    tables = pd.read_sql("SELECT name FROM sqlite_master WHERE type='table';", conn)

    schema_text = ""

    for table_name in tables["name"]:
        columns = pd.read_sql(f'PRAGMA table_info("{table_name}");', conn)

        schema_text += f"Table: {table_name}\n"
        for _, row in columns.iterrows():
            schema_text += f"- {row['name']} ({row['type']})\n"
        schema_text += "\n"

    conn.close()
    return schema_text

# execute sql query
def execute_sql(sql_query, db_path="database/data.db"):
    try:
        conn = sqlite3.connect(db_path)
        result = pd.read_sql(sql_query, conn)
        conn.close()
        return result
    except Exception as e:
        return None

if __name__ == "__main__":
    csv_file = "sample_data/sales.csv"
    df = load_csv(csv_file)
    save_to_sqlite(df, csv_file)
    table_name = get_table_name(csv_file)
    result = execute_sql(f"SELECT * FROM {table_name};")
    print(result)