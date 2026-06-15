# Day 3 Development Log

## Date

2026-06-16

## Main Objective

Refactor prompt architecture and add business insight generation layer to transform the project from a Text-to-SQL engine into a business analytics agent.

---

## Tasks Completed

### 1. Refactored Prompt Management

Previously, all prompts were hardcoded directly inside `llm_engine.py`.

Old structure:

```python
prompt = f""" ... """
```

New structure:

```text
prompts/
    sql_prompt.txt
    insight_prompt.txt
```

Implemented a reusable prompt loader function:

```python
def load_prompt(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        return file.read()
```

Benefits:

* Better code modularity
* Easier prompt iteration without modifying Python code
* Cleaner project structure for future scaling

---

### 2. Optimized SQL Prompt

Redesigned `sql_prompt.txt` to improve stability and reduce unnecessary token usage.

Added strict guardrails:

* SQL only output
* Single SELECT statement only
* No explanations or markdown
* No DML / DDL statements
* No system table access
* Prevent hallucinated columns/tables
* Force SQLite syntax compatibility

Result:

More deterministic SQL generation with lower token cost.

---

### 3. Added Business Insight Generation Pipeline

Built a second LLM call after SQL execution.

New pipeline:

```text
User Question
      ↓
Generate SQL
      ↓
Execute SQL
      ↓
Get Query Result
      ↓
Generate Business Insight
```

Implemented new function:

```python
def generate_business_insight(question, result):
```

Purpose:

Convert structured query results into business-oriented explanations.

Example:

Before:

```text
VIC | 2000
```

After:

```text
Victoria is the top-performing region by total revenue,
suggesting stronger regional sales performance.
```

---

### 4. Added Business Insight Prompt

Created new file:

```text
prompts/insight_prompt.txt
```

Prompt focuses on:

* Business interpretation instead of data repetition
* Avoiding technical SQL explanations
* Highlighting trends, risks, opportunities
* Limiting response to concise business language

Added anti-hallucination constraints:

* No unsupported assumptions
* Avoid overclaiming business conclusions

---

### 5. Refactored LLM Engine

Renamed API call function:

Old:

```python
ask_deepseek()
```

New:

```python
call_llm()
```

Reason:

Avoid provider-specific naming for future model replacement.

Added deterministic generation:

```python
temperature=0
```

Improvement:

More stable and repeatable SQL generation.

---

### 6. Fixed DataFrame Result Formatting

Problem:

SQL execution returns Pandas DataFrame, but raw object formatting is not suitable for LLM interpretation.

Old:

```python
[('VIC', 2000)]
```

New:

```python
result.to_string(index=False)
```

Improvement:

Cleaner structured input for second LLM call.

---

## Current Project Pipeline

```text
User Question
      ↓
Prompt Template Loader
      ↓
DeepSeek Call #1
      ↓
SQL Generation
      ↓
SQLite Execution
      ↓
Pandas DataFrame Result
      ↓
DeepSeek Call #2
      ↓
Business Insight Generation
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

Current version:

```text
AI Business Analyst Agent v1
```

---

## Next Step (Day 4)

Planned feature:

Visualization Layer

Target pipeline:

```text
Question
↓
SQL
↓
Result DataFrame
↓
Automatic chart generation
↓
Save chart as image
```

Possible libraries:

* matplotlib
* pandas plotting

Goal:

Transform raw analytical results into visual business reports.

---

## Git Commit

```bash
git add .
git commit -m "Add prompt templates and business insight generation pipeline"
git push
```

---

### 7. Fixed PRAGMA Bug for Table Names with Spaces

Problem:

`get_schema()` in `database.py` failed when a table name contained spaces (e.g. `Order Details`).

SQLite interpreted `Order` as the reserved keyword `ORDER`, causing a syntax error.

Old:

```python
columns = pd.read_sql(f"PRAGMA table_info({table_name});", conn)
```

New:

```python
columns = pd.read_sql(f'PRAGMA table_info("{table_name}");', conn)
```

Reason:

Double quotes in SQL tell SQLite to treat the wrapped text as an identifier (table or column name), not a keyword.

Result:

`get_schema()` now handles all table names regardless of spaces or reserved words.

---

### 8. Added Test Pipeline with Output Saving

Created `test.py` as the main entry point for running end-to-end agent tests.

Features:

* Runs the full pipeline: schema → SQL → execute → insight
* Automatically creates `output/` folder if it does not exist
* Saves results to a dated file with format: `YYYY-MM-DD-database_name-output.txt`

Output file naming logic:

```python
db_name = os.path.splitext(os.path.basename(DB_PATH))[0]
output_filename = f"{date.today()}-{db_name}-output.txt"
output_path = os.path.join("output", output_filename)
```

New project structure:

```text
output/
    2026-06-16-northwind-output.txt
test.py
```

---

### 9. Integrated Northwind Database for Testing

Replaced the small `sales.csv` sample with the Northwind `.db` database for more comprehensive testing.

Reason:

Northwind contains 13 tables with real business relationships (Customers, Orders, Products, Employees, etc.), enabling multi-table JOIN queries and more realistic business questions.

Key finding:

The existing `database.py` functions `get_schema()` and `execute_sql()` work directly with any SQLite `.db` file by passing the `db_path` parameter — no CSV import step required.

Test question used:

```text
Which country has the most customers?
```

Result:

```text
USA — 13 customers
```

Insight generated:

```text
The USA is the primary market with the highest customer concentration,
which suggests a strong market presence but also indicates a potential
risk of over-reliance on a single country for revenue.
```

---

## Updated Project Status

Completed:

* Project setup
* CSV → SQLite database
* Natural language → SQL generation
* SQL execution engine
* External prompt management
* Business insight generation
* Automated test pipeline with dated output files
* Northwind multi-table database integration

Current version:

```text
AI Business Analyst Agent v1.1
```

---

## Updated Git Commit

```bash
git add .
git commit -m "Add test pipeline, Northwind support, and Day 3 dev notes"
git push
```
