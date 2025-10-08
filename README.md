# Autonomous Data Analyst (CSV Explorer Agent)

![License](https://img.shields.io/badge/license-MIT-blue.svg)

## Description
The Autonomous Data Analyst takes a natural language query and a target CSV file. It automatically extracts the schema (headers and sample rows) of the CSV, passes that context to an LLM, and asks the LLM to write a Python `pandas` script to answer the query. It then executes the script locally and returns the result.

## Features
- **Privacy-First Data Context:** Only the column headers and first 3 rows are sent to the LLM; the main dataset never leaves your machine.
- **Autonomous Scripting:** Automatically generates the required `pandas` code to perform the analysis.
- **Local Execution:** Runs the generated code locally to process the full dataset and capture the output.

## Setup
1. `pip install -r requirements.txt`
2. Set your `OPENAI_API_KEY` in your environment.

## Usage
Run the agent, providing a query and a CSV file:
```bash
python src/data_agent.py --file data.csv --query "What is the average value in the 'price' column?"
```
