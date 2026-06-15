# Day 2 — Core AI Pipeline Development

## Objective

Build the core backend pipeline for the AI Business Analyst Agent based on a Vanna-style Text-to-SQL architecture.

Target workflow:

```text
Natural Language Question
        ↓
LLM generates SQL
        ↓
SQLite executes SQL
        ↓
Return query result
```

---

## 1. Database Layer Development (`database.py`)

Implemented the complete SQLite database layer.

Completed functions:

### `load_csv()`

Read CSV files into Pandas DataFrame.

```python
load_csv(csv_file)
```

Added column name cleaning to remove hidden spaces.

---

### `get_table_name()`

Automatically extract table name from CSV filename.

Example:

```text
sample_data/sales.csv → sales
```

Using:

```python
Path(csv_file).stem
```

---

### `save_to_sqlite()`

Store DataFrame into SQLite database.

Features:

* Dynamic table name generation
* Automatic overwrite (`replace`)
* Local database storage

Database location:

```text
database/data.db
```

---

### `preview_table()`

Preview database content.

Purpose:

* Verify successful insertion
* Quick data inspection

---

### `get_schema()`

Read SQLite database schema.

Can automatically detect:

* Table names
* Column names
* Data types

Example output:

```text
sales:
- data TEXT
- region TEXT
- revenue INTEGER
```

Purpose:

Provide schema context for LLM SQL generation.

---

### `execute_sql()`

Execute SQL queries on SQLite database.

Example:

```sql
SELECT * FROM sales;
```

Purpose:

Serve as execution engine after LLM generates SQL.

---

## 2. DeepSeek API Integration (`llm_engine.py`)

Integrated DeepSeek API using OpenAI SDK compatibility.

Security design:

* API key stored in `.env`
* Environment variable loading with `python-dotenv`

Structure:

```text
.env
DEEPSEEK_API_KEY=xxxxxx
```

Implemented:

```python
ask_deepseek(prompt)
```

Purpose:

General communication layer between Python and DeepSeek.

---

## 3. SQL Generation System

Implemented prompt engineering for SQL generation.

Function:

```python
generate_sql(schema, question)
```

Prompt structure:

```text
Database Schema
+ User Question
+ SQL-only output constraint
```

Example:

Input:

```text
Which region has the highest total revenue?
```

DeepSeek Output:

```sql
SELECT region, SUM(revenue) AS total_revenue
FROM sales
GROUP BY region
ORDER BY total_revenue DESC
LIMIT 1;
```

---

## 4. End-to-End Pipeline Completed

Successfully connected all components.

Current pipeline:

```text
User Question
        ↓
Read SQLite schema
        ↓
DeepSeek generates SQL
        ↓
Python executes SQL
        ↓
Return query result
```

Real test:

Question:

```text
Which region has the highest total revenue?
```

Generated SQL:

```sql
SELECT region, SUM(revenue) AS total_revenue
FROM sales
GROUP BY region
ORDER BY total_revenue DESC
LIMIT 1;
```

Result:

```text
region    total_revenue
VIC       2000
```

This confirms the Text-to-SQL pipeline is fully operational.

---

## 5. Technical Problems Solved

### Problem 1 — Hidden CSV column spaces

Issue:

```text
sqlite3.OperationalError: no such column: region
```

Cause:

CSV column names contained hidden spaces.

Solution:

```python
df.columns = df.columns.str.strip()
```

---

### Problem 2 — Git staging understanding

Learned Git workflow:

```text
Working Directory
        ↓
git add .
        ↓
Staging Area
        ↓
git commit
        ↓
git push
```

Understood VS Code file colors:

* Yellow M = Modified
* Green U = Untracked

---

## Current Project Progress

Completed:

```text
[✓] Python project setup
[✓] Git + GitHub workflow
[✓] Virtual environment setup
[✓] Secure API management (.env)

[✓] CSV ingestion
[✓] SQLite database storage
[✓] Schema extraction
[✓] SQL execution

[✓] DeepSeek API integration
[✓] Prompt engineering
[✓] SQL generation

[✓] End-to-End Text-to-SQL pipeline
```

Overall completion:

```text
~70%
```

---

## Next Step (Day 3)

Implement Business Insight Generation.

Target pipeline:

```text
User Question
        ↓
Generate SQL
        ↓
Execute SQL
        ↓
Send SQL result back to DeepSeek
        ↓
Generate business insight
```

Example:

Raw result:

```text
VIC 2000
```

Expected output:

```text
Victoria generated the highest revenue, indicating stronger regional market performance compared with other areas.
```

---

## Engineering Reflection

Current project direction is no longer a simple Text-to-SQL chatbot.

The project is evolving toward:

```text
AI Business Analyst Agent
```

Core competencies demonstrated:

* Python engineering
* SQLite database management
* API integration
* Prompt engineering
* LLM application development
* Natural Language to SQL pipeline design
* Git/GitHub workflow
* Secure credential management
