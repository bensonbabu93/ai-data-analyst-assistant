# AI Data Analyst Assistant

An AI-powered data analysis tool that allows users to explore datasets using natural language.

Users can upload a CSV dataset, ask questions about the data, and receive both computed results and AI-generated insights.

This project demonstrates practical **AI engineering + data analysis workflows**.

---

# Features

• Upload and analyze CSV datasets
• Automatic dataset profiling
• Natural language questions about the data
• Pandas-based data analysis
• AI-generated explanations using an LLM
• Suggested question prompts for easier exploration
• Interactive Streamlit user interface

---

# Example Workflow

1. Upload a dataset (CSV)
2. Explore dataset statistics
3. Ask a question about the data
4. The system analyzes the dataset using Python
5. An LLM generates a clear explanation of the insight

---

# Screenshots

## Dataset Overview

![Dataset Overview](screenshots/screenshot_1_dataset_preview.png)

---

## Asking Questions

![Question Input](screenshots/screenshot_2_question_input.png)

---

## AI Generated Insight

![AI Insight](screenshots/screenshot_3_ai_insight.png)

---

# Tech Stack

Python
Pandas
Streamlit
Groq API (LLaMA models)

---

# Installation

Clone the repository

```
git clone https://github.com/bensonbabu93/ai-data-analyst-assistant.git
```

Navigate to the project folder

```
cd ai-data-analyst-assistant
```

Create a virtual environment

```
python -m venv venv
```

Activate the environment

Windows

```
venv\Scripts\activate
```

Install dependencies

```
pip install -r requirements.txt
```

Create a `.env` file

```
GROQ_API_KEY=your_api_key_here
```

Run the application

```
streamlit run app.py
```

---

# Example Questions

• What are the top 3 products by revenue?
• Which category sold the most units?
• What is the average price?
• What is the total revenue?

---

# Project Structure

```
ai-data-analyst-assistant
│
├── app.py
├── analyzer.py
├── llm_helper.py
├── requirements.txt
│
├── sample_data
│     └── sales_data.csv
│
├── screenshots
│
└── README.md
```

---

# What This Project Demonstrates

• AI-assisted data analysis
• LLM-powered insight generation
• Data manipulation using Pandas
• Building interactive AI applications with Streamlit
• Designing end-to-end AI data workflows

---

# Future Improvements

• Automatic dataset understanding for any CSV
• Visualization generation
• Support for SQL databases
• Conversational memory for follow-up questions

---

# Author
Benson Babu
Built as part of an AI engineering portfolio project.
