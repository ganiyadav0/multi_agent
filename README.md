# Multi-Agent Finance Research System

A Python-based AI application that analyzes stock market news using specialized LLM agents and generates structured market intelligence reports.

The system uses Google Gemini API for analysis, NewsAPI for news retrieval, SQLite for report storage, and Streamlit for visualization.

## Features

- Fetches recent Indian stock market news.
- Analyzes market events using specialized AI agents.
- Identifies potentially affected sectors and stocks.
- Generates consolidated market intelligence reports.
- Produces structured JSON responses.
- Stores reports in a SQLite database.
- Displays report history through an interactive Streamlit dashboard.

## System Architecture

```text
NewsAPI
   |
   v
Market Scout Agent
   |
   v
Sector Impact Agent
   |
   v
Stock Impact Agent
   |
   v
Multi-Event Aggregator Agent
   |
   v
SQLite Database
   |
   v
Streamlit Dashboard
```

## Agent Responsibilities

| Agent | Responsibility |
|---|---|
| Market Scout Agent | Identifies market events and their potential implications |
| Sector Impact Agent | Analyzes potentially affected sectors |
| Stock Impact Agent | Identifies potentially affected stocks |
| Multi-Event Aggregator | Combines individual analyses into a consolidated report |

## Tech Stack

- Python
- Google Gemini API
- NewsAPI
- SQLite
- Streamlit
- JSON
- Python-dotenv
- Requests

## Project Structure

```text
Multi_agent_finance/
├── main.py
├── llm.py
├── news.py
├── agents.py
├── sql_lite_db.py
├── app.py
├── .env
├── .gitignore
└── finance.db
```

## Installation and Setup

### 1. Create a virtual environment

```bash
python -m venv multi_agent
```

### 2. Activate the virtual environment

Windows PowerShell:

```powershell
.\multi_agent\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install google-genai requests python-dotenv streamlit
```

### 4. Configure API keys

Create a `.env` file in the project directory.

```env
GOOGLE_API_KEY=your_gemini_api_key
NEWS_API_KEY=your_newsapi_key
```

Do not upload API keys to GitHub.

## Running the Application

### Generate a market intelligence report

```bash
python main.py
```

### Launch the Streamlit dashboard

```bash
streamlit run app.py
```

Open the local URL displayed in the terminal.

## Application Workflow

1. Retrieve stock market news using NewsAPI.
2. Analyze headlines using the Market Scout Agent.
3. Identify potentially affected sectors.
4. Analyze potential stock-level impacts.
5. Aggregate individual analyses into a final report.
6. Store the structured report in SQLite.
7. Display reports through the Streamlit dashboard.

## Report Components

- Market Summary
- Potential Opportunities
- Potential Risks
- Uncertainties

## Database

Generated reports are stored in the `reports` table of the SQLite database.

| Column | Description |
|---|---|
| id | Unique report identifier |
| report | Report stored as JSON text |
| created_at | Report creation timestamp |

## Security

API credentials are managed using environment variables.

Recommended `.gitignore` entries:

```text
.env
multi_agent/
__pycache__/
*.pyc
finance.db
```

## Current Limitations

- Analysis is based on news headlines.
- LLM-generated insights may contain inaccuracies.
- Agents execute through a predefined sequential workflow.
- Continuous background monitoring is not implemented.

## Future Enhancements

- Live stock price integration.
- Retrieval-Augmented Generation (RAG).
- Full news article analysis.
- Parallel agent execution.
- Automated market monitoring.
- Improved error handling and response validation.
- Source verification.

## Disclaimer

This project is developed for educational and research purposes.
The generated reports should not be considered financial advice
or investment recommendations.
