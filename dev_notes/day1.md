# Day 1 — Project Setup and Software Engineering Basics

## Project Goal

Build an AI Business Analyst Agent inspired by Vanna AI.

Pipeline:

CSV → SQLite → LLM → SQL → Visualization → Business Insight


## What I Learned Today

### 1. Git Initialization

Command:

git init

Meaning:

Initialize version control for the whole project.


### 2. Python Virtual Environment

Command:

python -m venv venv

Meaning:

Create an isolated Python environment.

Packages installed inside this environment will not affect global Python.


### 3. Why Use requirements.txt

Purpose:

Store all project dependencies.

Other developers can reproduce the exact environment.


### 4. Software Engineering Thinking

A program is not writing code.

A program is data flowing between modules.


database.py
→ llm_engine.py
→ sql_executor.py
→ visualization.py
→ insight_generator.py


## Reflection

Previously I focused on data analysis in Jupyter Notebook.

Today I learned that real software development requires modular design and dependency management.