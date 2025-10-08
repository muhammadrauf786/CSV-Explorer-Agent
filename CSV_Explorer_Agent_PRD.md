# Product Requirements Document (PRD)

**Project Title:** Autonomous Data Analyst (CSV Explorer Agent)
**Category:** Python - AI Agents & Orchestration
**Target Audience:** Data Analysts, Researchers.

## 1. Executive Summary & Objective
The Autonomous Data Analyst takes a natural language query and a CSV file, then autonomously writes and executes a Python `pandas` script to answer the query. By supplying the LLM with the CSV headers and sample rows, the agent can write the correct dataframe operations, execute them safely, and return the final analytic result to the user.

## 2. Core Features & Capabilities
- **Schema Extraction:** Automatically reads the first few rows of a CSV to determine column names and data types.
- **Code Generation:** Prompts OpenAI to generate a short Python script using `pandas` that performs the requested analysis (e.g., "What is the average sales price?").
- **Sandboxed Execution:** Executes the generated script via `subprocess`, capturing the printed output.
- **Result Presentation:** Returns the output of the data analysis directly to the user.

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Key Libraries:** `openai`, `argparse`, `pandas`, `subprocess`

### 3.1 Required Directory Structure
```text
CSV_Explorer_Agent/
├── CSV_Explorer_Agent_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   └── data_agent.py
└── tests/
    └── test_data_agent.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** AI Data Assistant tool.
- **Commit Strategy (Backdating Script):**
  - **Commit 1:** Message: `Initial setup for CSV Explorer Agent`.
  - **Commit 2:** Message: `Add CSV schema extraction logic`.
  - **Commit 3:** Message: `Integrate LLM code generation and subprocess execution for pandas`.

## 5. Security & Edge Cases
- **Data Privacy:** Do *not* send the entire CSV to the LLM API. Only send the column headers and the first 2-3 rows as context. The actual data processing happens locally on the user's machine.
