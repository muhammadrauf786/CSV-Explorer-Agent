import argparse
import os
import sys
import subprocess
import json

try:
    import pandas as pd
except ImportError:
    print("Please install pandas: pip install pandas")
    sys.exit(1)

try:
    import openai
except ImportError:
    openai = None

def extract_schema(csv_path: str) -> str:
    try:
        df = pd.read_csv(csv_path, nrows=3)
        schema = {
            "columns": list(df.columns),
            "dtypes": {k: str(v) for k, v in df.dtypes.items()},
            "sample_data": df.to_dict(orient="records")
        }
        return json.dumps(schema, indent=2)
    except Exception as e:
        print(f"Error reading CSV {csv_path}: {e}")
        sys.exit(1)

def generate_pandas_script(query: str, schema_json: str, csv_path: str) -> str:
    if not openai:
        return "print('OpenAI not installed.')"
        
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return "print('OPENAI_API_KEY not set.')"

    openai.api_key = api_key
    
    prompt = f"""You are a Data Scientist.
I need a Python pandas script to answer the following query:
"{query}"

The dataset is located at: {csv_path}
Here is the schema and a 3-row sample of the dataset:
{schema_json}

Write a complete, runnable Python script that uses pandas to read the CSV, perform the analysis, and print the final answer to stdout.
Output ONLY raw Python code (no markdown blocks, no explanations).
"""
    
    try:
        completion = openai.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a Python data analysis code generator."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=500
        )
        
        code = completion.choices[0].message.content.strip()
        if code.startswith("```python"):
            code = code[9:]
        if code.startswith("```"):
            code = code[3:]
        if code.endswith("```"):
            code = code[:-3]
            
        return code.strip()
    except Exception as e:
        return f"print('AI Error: {str(e)}')"

def execute_script(script_path: str) -> str:
    try:
        result = subprocess.run(
            [sys.executable, script_path],
            capture_output=True,
            text=True,
            timeout=15
        )
        if result.returncode == 0:
            return result.stdout.strip()
        else:
            return f"Error executing script:\n{result.stderr.strip()}"
    except subprocess.TimeoutExpired:
        return "Execution timed out."
    except Exception as e:
        return str(e)

def main():
    parser = argparse.ArgumentParser(description="Autonomous Data Analyst Agent")
    parser.add_argument("--file", type=str, required=True, help="Path to the target CSV file")
    parser.add_argument("--query", type=str, required=True, help="Analytical question to ask about the data")
    args = parser.parse_args()

    print(f"[*] Extracting schema from {args.file}...")
    schema_json = extract_schema(args.file)
    
    print(f"[*] Analyzing query: '{args.query}'")
    print("[*] Requesting AI to generate pandas script...")
    
    script_code = generate_pandas_script(args.query, schema_json, args.file)
    script_path = "generated_analysis.py"
    
    with open(script_path, 'w', encoding='utf-8') as f:
        f.write(script_code)
        
    print(f"[*] Script generated and saved to {script_path}. Executing analysis...\n")
    
    result = execute_script(script_path)
    
    print("==========================================")
    print("             ANALYSIS RESULT")
    print("==========================================")
    print(result)

if __name__ == "__main__":
    main()
