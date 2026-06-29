# AI Business Analyst Agent

> 一个基于 DeepSeek API 的 Text-to-SQL 商业分析助手，支持自然语言提问、自动生成图表和中文业务洞察。

A Text-to-SQL agent that lets you ask business questions in plain language and get SQL results, data tables, charts, and AI-generated insights — no SQL knowledge required.

![Python](https://img.shields.io/badge/Python-3.10+-blue) ![Streamlit](https://img.shields.io/badge/UI-Streamlit-red) ![DeepSeek](https://img.shields.io/badge/LLM-DeepSeek-green)

---

## Demo

Ask a question like:
> "What are the top 10 products by total sales?"

The agent will:
1. Generate the SQL query automatically
2. Execute it against your database
3. Display the results as a table and bar chart
4. Provide a concise business insight in Chinese

---

## Features

- Natural language → SQL (powered by DeepSeek API)
- Supports SQLite `.db` files and `.csv` uploads
- Auto-generates bar charts when results contain numeric data
- Business insights returned in Chinese
- Graceful error handling — no crashes on bad SQL
- One-click launch via `start.bat`

---

## Architecture

```
User Question
→ agent.py: ask()
→ database.py: get_schema()
→ llm_engine.py: generate_sql()   # DeepSeek API + sql_prompt.txt
→ database.py: execute_sql()
→ llm_engine.py: generate_business_insight()   # insight_prompt.txt
→ Returns: (sql, DataFrame, insight)
→ app.py: renders table, chart, insight
```

The project follows a layered architecture:

| Layer | File | Responsibility |
|-------|------|----------------|
| UI | `app.py` | Streamlit web interface |
| Agent | `agent.py` | Pipeline orchestration |
| LLM | `llm_engine.py` | DeepSeek API calls, prompt management |
| Data | `database.py` | SQLite queries, CSV loading |
| Prompts | `prompts/` | External prompt templates |

---

## Tech Stack

- **LLM:** DeepSeek API (via OpenAI-compatible SDK)
- **UI:** Streamlit
- **Data:** SQLite, Pandas
- **Charts:** Plotly
- **Language:** Python 3.10+

---

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/domiuu96145-boop/ai-business-analyst.git
cd ai-business-analyst
```

### 2. Create a virtual environment and install dependencies

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Set up your API key

Create a `.env` file in the project root:

```
DEEPSEEK_API_KEY=your_api_key_here
```

### 4. Launch the app

Double-click `start.bat`, or run:

```bash
streamlit run app.py
```

---

## Usage

1. Open the app in your browser (default: `http://localhost:8501`)
2. Choose a data source — use the built-in Northwind database or upload your own `.csv` / `.db` file
3. Type your question in plain language
4. Click **提交** and view the SQL, results, chart, and insight

---

## Sample Questions (Northwind Database)

- What are the top 10 products by total sales?
- Which country has the most customers?
- What is the monthly order trend in 1997?
- Which employee processed the most orders?

---

## Project Background

Built as a learning project to understand how LLM-powered data agents work — inspired by the architecture of [Vanna AI](https://github.com/vanna-ai/vanna). The project covers the full stack from database querying to LLM integration to web UI.
