---

title: AI SQL Agent
emoji: 🚀
colorFrom: pink
colorTo: indigo
sdk: gradio
sdk_version: 4.44.0
python_version: 3.10
app_file: app.py
pinned: false
---

# 🚀 AI SQL Agent (OpenEnv Hackathon Project)

An AI-powered SQL agent that converts natural language into SQL queries, executes them on a database, and returns results with explanations and scoring.

---

## 🔥 Features

- 🧠 Natural Language → SQL conversion (LLM-powered)
- ⚡ Executes SQL queries on SQLite database
- 🛠 Auto error correction for queries
- 📊 Data visualization (charts)
- 📘 SQL explanation (easy to understand)
- 🎯 Reward-based evaluation system
- 🧪 Multiple tasks (easy → medium → hard)
- 🤖 OpenEnv compliant environment

---

## 🧩 Project Structure
---
title: AI SQL Agent
emoji: 🤖
colorFrom: pink
colorTo: indigo
sdk: gradio
sdk_version: 4.44.0
app_file: app.py
pinned: false
---

# 🚀 AI SQL Agent (OpenEnv Hackathon Project)

An AI-powered SQL agent that converts natural language into SQL queries, executes them on a database, and returns results with explanations and scoring.

---

## 🔥 Features

- 🧠 Natural Language → SQL conversion (LLM-powered)
- ⚡ Executes SQL queries on SQLite database
- 🛠 Auto error correction for queries
- 📊 Data visualization (charts)
- 📘 SQL explanation (easy to understand)
- 🎯 Reward-based evaluation system
- 🧪 Multiple tasks (easy → medium → hard)
- 🤖 OpenEnv compliant environment

---

## 🧩 Project Structure
app.py
requirements.txt
openenv.yaml
data.db

env/
environment.py
database.py

grader/
grader.py

tasks/
easy.py
medium.py
hard.py


---

## ⚙️ How It Works

1. User enters a natural language query  
2. AI converts it into SQL  
3. Query is executed on database  
4. Results + explanation are shown  
5. Agent is scored based on correctness  

---

## 🧪 Tasks

- **Easy** → Basic SELECT queries  
- **Medium** → Filtering, conditions  
- **Hard** → Complex queries, joins  

---

## 🏆 OpenEnv Compliance

- ✅ Observation space defined  
- ✅ Action space (SQL query)  
- ✅ Reward function (0–1 scoring)  
- ✅ Multi-level tasks  
- ✅ Deterministic graders  

---

## 🚀 Deployment

Deployed on Hugging Face Spaces using Gradio.

---

## 👨‍💻 Author

Snehangshu Das