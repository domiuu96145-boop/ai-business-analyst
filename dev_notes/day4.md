# Day 4 Development Log

## Date

2026-06-18

## Main Objective

Build a unified `ask()` entry point and CLI interaction layer, transforming the project from a script-based tool into an interactive agent.

---

## Tasks Completed

### 1. Created `agent.py` — Unified Entry Point

Previously, running a query required manually editing `test.py` to change the data source path and question.

New approach: a single `ask()` function that hides all internal complexity.

```python
def ask(question, data_source="database/northwind.db"):
    db_path = prepare_database(data_source)
    schema = get_schema(db_path=db_path)
    sql = generate_sql(schema, question)
    result = execute_sql(sql, db_path=db_path)
    insight = generate_business_insight(question, result)
    return sql, result, insight
```

Design principle applied:

Hide complexity behind a simple interface. The caller does not need to know how the database is loaded, how SQL is generated, or how the insight is produced.

Also added `prepare_database()` to handle both CSV and `.db` inputs:

```python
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
```

---

### 2. Created `cli.py` — Interactive Command Line Interface

Built a loop-based CLI that allows users to ask unlimited questions against a chosen data source without touching any code.

Key interaction flow:

```text
python cli.py
↓
Enter data source path
↓
Enter question (loop)
↓
Print SQL + Result + Insight
↓
Type 'exit' to quit
```

Design details:

* Empty input is silently skipped with `continue`
* `if __name__ == "__main__"` guard prevents auto-execution on import
* `result.to_string(index=False)` removes DataFrame row numbers for cleaner output

---

### 3. Discovered: Question Precision Affects SQL Quality

During CLI testing, two versions of the same question produced different results.

| Question | SQL generated | Correct? |
|----------|--------------|---------|
| "第二个高的员工是谁" | ORDER BY HireDate | No |
| "Which employee has the second highest total sales amount?" | ORDER BY total sales | Yes |

Root cause:

The word "高" without context is ambiguous — the LLM guessed the wrong metric. The more specific the question, the more accurate the SQL.

Key learning:

Text-to-SQL quality is partly a function of question quality. Vague natural language produces unreliable SQL.

---

### 4. Identified Current Limitation: No Conversation Memory

When asked "What was my first question?", the agent generated irrelevant SQL instead of recalling context.

Root cause:

Each `ask()` call is stateless. There is no memory of previous questions or results.

Planned fix:

Day 6 — save successful question + SQL pairs to `examples.json` for future retrieval.

---

## Current Project Pipeline

```text
python cli.py
      ↓
Enter data source (CSV or .db)
      ↓
prepare_database()
      ↓
get_schema()
      ↓
User enters question (loop)
      ↓
generate_sql()
      ↓
execute_sql()
      ↓
generate_business_insight()
      ↓
Print SQL + Result + Insight
```

---

## Current Project Status

Completed:

* Project setup
* CSV → SQLite database
* Natural language → SQL generation
* SQL execution engine
* External prompt management
* Business insight generation
* Automated test pipeline with dated output files
* Northwind multi-table database integration
* Unified `ask()` entry point
* CLI interactive loop

Current version:

```text
AI Business Analyst Agent v1.2
```

---

## Next Steps

Day 5 — Error handling layer:

* What happens when SQL fails to execute?
* What happens when the LLM returns invalid SQL?
* Graceful error messages instead of crashes

Day 6 — Conversation memory:

* Save successful question + SQL pairs to `examples.json`
* Retrieve relevant examples before generating new SQL

Day 7 — `should_generate_chart()`:

* Decide whether a chart is appropriate based on result shape
* Auto-generate and save chart as image

Day 8 — Streamlit UI

---

## Git Commit

```bash
git add .
git commit -m "Add agent.py ask() entry point and CLI interactive loop"
git push
```
