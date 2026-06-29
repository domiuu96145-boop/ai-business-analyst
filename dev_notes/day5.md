# Day 5 Development Log

## Date

2026-06-29

## Main Objective

Polish and complete the project for portfolio presentation: add error handling, build Streamlit UI, improve UX, and clean up the codebase.

---

## Tasks Completed

### 1. Error Handling Layer

Previously, any failure in the pipeline would crash the program with a Python traceback. Added graceful error handling across three files.

**`database.py` — `execute_sql()`:**
Wrapped `pd.read_sql()` in `try/except`. On SQL failure, returns `None` instead of crashing.

```python
def execute_sql(sql_query, db_path="database/data.db"):
    try:
        conn = sqlite3.connect(db_path)
        result = pd.read_sql(sql_query, conn)
        conn.close()
        return result
    except Exception as e:
        return None
```

**`llm_engine.py` — `generate_sql()`:**
LLM sometimes wraps SQL in markdown code blocks (` ```sql ... ``` `). Added a cleanup step to strip these before returning.

```python
raw = call_llm(prompt)
sql = raw.replace("```sql", "").replace("```", "").strip()
return sql
```

Also moved `client = OpenAI(...)` inside `call_llm()` so it reads the API key fresh on every call, instead of once at module load time. This was necessary for the sidebar API key input to work correctly.

**`agent.py` — `ask()`:**
Added three checkpoints after each pipeline step:
- If SQL is empty → return early with error message
- If `execute_sql()` returns `None` → return early with error message
- If result DataFrame is empty → skip insight generation, return empty message

Design principle: `ask()` always returns the same `(sql, result, insight)` tuple format, even on failure. This keeps `cli.py` and `app.py` from needing special-case logic.

---

### 2. Streamlit Web UI (`app.py`)

Replaced the empty `app.py` placeholder with a fully functional web interface.

Key components:
- **Sidebar:** API Key input (password-masked), data source selector
- **Main area:** Question input, Submit button, results display
- **Output sections:** Generated SQL (with syntax highlighting), query result table, auto chart, business insight

Design decision: API key is set via `os.environ["DEEPSEEK_API_KEY"] = api_key` at runtime, so `llm_engine.py` reads it without any code changes. Falls back to `.env` if sidebar is empty.

---

### 3. Auto Chart Generation

Added automatic chart rendering after query results. Logic:

1. Detect numeric columns and text columns in the result
2. Skip columns ending in `id` (these are foreign keys, not metrics)
3. If the text column name contains time keywords (`month`, `year`, `date`, `月`, `年`, etc.) → render a **line chart**
4. Otherwise → render a **horizontal bar chart**, sorted by value

Horizontal bar charts were chosen over vertical ones because product/category names are often long and get unreadable when rotated on a vertical axis.

Only renders a chart if result has more than 1 row — a single-bar chart has no comparison value.

---

### 4. Chinese Business Insights

Updated `prompts/insight_prompt.txt` to always return insights in Chinese by adding:

```
* Always respond in Chinese, regardless of the language of the question.
```

Design reasoning: the SQL prompt stays in English (SQL is language-agnostic and English prompts use fewer tokens). Only the insight output is localized. This minimizes token cost while delivering a Chinese-language user experience.

---

### 5. File Upload Feature

Added `st.file_uploader()` in the sidebar to support uploading `.csv`, `.db`, and `.sqlite` files. Uploaded files are written to a system temp directory (`tempfile.NamedTemporaryFile`) and used for the session only — nothing is written to the project folder.

Also updated `agent.py` `prepare_database()` to:
- Save CSV-converted SQLite files to temp (not `database/data.db`)
- Accept `.sqlite` extension alongside `.db`

---

### 6. One-Click Launch (`start.bat`)

Created `start.bat` in the project root. Double-clicking it activates the virtual environment and runs Streamlit automatically — no terminal knowledge required.

```bat
@echo off
cd /d %~dp0
call venv\Scripts\activate
streamlit run app.py
pause
```

---

### 7. README

Wrote `README.md` with project description, architecture diagram, feature list, tech stack, setup instructions, and sample questions for the Northwind database.

---

### 8. Codebase Cleanup

Removed files that were no longer needed:
- `test.py` — early test script, replaced by the Streamlit UI
- `output/` — folder for saved test outputs, no longer used
- `insight_generator.py`, `sql_executor.py`, `visualization.py` — empty placeholder files
- `sample_data/sales.csv` — early test data, replaced by Northwind

---

## Bugs Fixed

**Bug:** LLM client initialized at module load time, so runtime API key injection via `os.environ` had no effect.
**Fix:** Moved `client = OpenAI(...)` inside `call_llm()`.

**Bug:** Uploaded `.sqlite` files rejected by both the file uploader and `prepare_database()`.
**Fix:** Added `"sqlite"` to `st.file_uploader(type=[...])` and updated the `elif` condition in `prepare_database()`.

**Bug:** Chart Y-axis showed `ProductID` (a foreign key) instead of a meaningful metric.
**Fix:** Added filter to skip columns whose names end in `id` when selecting the Y-axis column.

---

## Current Project Pipeline

```
Double-click start.bat
      ↓
Streamlit opens in browser
      ↓
User enters API Key + selects data source
      ↓
User types question → clicks 提交
      ↓
agent.py: ask()
      ↓
database.py: get_schema()
      ↓
llm_engine.py: generate_sql() → clean SQL
      ↓
database.py: execute_sql() [with error handling]
      ↓
llm_engine.py: generate_business_insight()
      ↓
app.py: renders SQL + table + chart + insight
```

---

## Current Project Status

Completed:
- Project setup
- CSV → SQLite pipeline
- Natural language → SQL generation
- SQL execution engine
- External prompt management
- Business insight generation (Chinese output)
- Error handling layer
- Streamlit web UI
- Auto chart generation (bar + line)
- File upload support (.csv / .db / .sqlite)
- API Key input in UI
- One-click launch (start.bat)
- README documentation
- Codebase cleanup

Current version: **AI Business Analyst Agent v2.0**

---

## Next Steps (Optional)

- Conversation memory: save successful Q+SQL pairs to `examples.json` for few-shot prompting
- Deploy to Streamlit Cloud for public demo link
