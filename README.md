# AI Data Analyst Agent

An AI-powered data analyst agent built with Python, featuring functional tool calling, LangGraph orchestration, Groq, DuckDB, and Streamlit.

## Live Demo

[Try the AI Data Analyst Agent](https://aiagentdataanalyst.streamlit.app/)

## Overview

This project allows users to upload datasets, ask questions in natural language, and receive data-driven answers. The agent uses an LLM to understand questions, select appropriate tools, execute analysis, and return results.

## Features

- Upload CSV and Excel datasets.
- Automated data preparation and validation.
- Descriptive statistics and correlation analysis.
- SQL queries using DuckDB.
- Interactive data visualizations using Plotly.
- Dataset quality inspection.
- Natural language interaction through an AI agent.
- Evaluation of agent responses.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Data processing and analysis |
| NumPy | Numerical operations |
| LangChain | LLM integration and tool calling |
| LangGraph | Agent workflow orchestration |
| Groq | LLM inference |
| DuckDB | SQL-based data analysis |
| Plotly | Interactive visualizations |
| Streamlit | Web application interface |
| Pydantic | Data validation and structured schemas |
| Pytest | Testing and evaluation |
| LangSmith | Agent tracing and monitoring |

## How It Works

1. **Dataset Upload:** The user uploads a CSV or Excel file.
2. **Data Processing:** The dataset is loaded, prepared, and validated.
3. **User Input:** The user asks a question in natural language.
4. **LLM Reasoning:** Groq interprets the question and determines which tool is required.
5. **Tool Execution:** LangGraph coordinates the workflow and executes the selected tools.
6. **Analysis:** The tools perform statistical analysis, SQL queries, quality checks, or chart generation.
7. **Response:** The agent returns the results through the Streamlit interface.

## Project Structure

```text
AI_Agent_Data_Analyst/
│
├── Agent/          # Agent state, nodes, prompts, LLM and graph
├── Data/           # Dataset loading, processing and validation
├── Tools/          # Analysis, SQL, charts and quality tools
├── Test/           # Project tests
├── Evaluation/     # Agent evaluation and results
├── data/           # Sample dataset
│
├── app.py          # Streamlit application
├── main.py         # Command-line entry point
├── requirements.txt
└── .env.example
```


## Run the Application

```bash
streamlit run app.py
```

## Evaluation

Run the agent evaluation:

```bash
python Evaluation/evaluate_agent.py
```

The evaluation checks the accuracy of the agent's responses against predefined expected answers and saves the results in `Evaluation/evaluation_results.csv`.

## Future Improvements

- Expand agent evaluation with more complex questions.
- Improve SQL query security.
- Deploy the application to a cloud platform.
- Add support for larger datasets and more analytical workflows.

## Author
Agboola Kehinde Oluwaseun FlyVark AI 
GitHub: [kenetworkltd-oss](https://github.com/kenetworkltd-oss)

