# CSV Explorer Agent: Chat With Your CSV in Python

A small Python experiment in natural language data analysis. It extracts a CSV schema with a three row sample, asks a model to write a pandas script answering your question, saves the script, and runs it locally.

Full write-up: https://muhammadrauf.com/chat-with-csv-ai-data-analyst-python/

## Scope and safety, read first

Generated code runs as a normal subprocess with your full user permissions. There is no sandbox, despite the requirements document claim: no restricted namespace, no import limits, no file or network restrictions, only a fifteen second timeout. A generated style script writing a proof file to disk was verified in the 2026-12-27 check. Do not run this on data, folders, or machines you care about without adding approval and real restrictions first. The first three rows are sent to the model with real values, plus column names and your question. That is data minimisation, not privacy. Schema types come from three rows, so leading zero identifiers become integers, dates stay text, missing values put invalid NaN into the schema JSON, and duplicate columns are silently renamed. Model side failures become printable scripts executed under an analysis result banner with exit zero. An error message containing an apostrophe produces a generated script that does not compile. Only a lowercase python fence is stripped; capitalised fences and prose before code break execution. The generated file silently overwrites any existing file of the same name in the working folder. Live model behaviour was not verified in the check because the package was unavailable.

## Features

- Schema extraction: columns, inferred types, three row sample
- Model generated pandas script from a natural language question
- Local execution with captured output and fifteen second timeout
- Required file and query flags on the command line

## Installation

```bash
git clone https://github.com/muhammadrauf786/CSV-Explorer-Agent.git
cd CSV-Explorer-Agent
pip install -r requirements.txt
python src/data_agent.py --file data.csv --query "What is the average value in the price column?"
```

Set OPENAI_API_KEY in your environment for a live run. Python 3.9 or newer. Use a copy of a harmless CSV in a throwaway folder.

## Testing

```bash
python -m unittest discover -s tests -v
```

One test exists and passed in the 2026-12-27 check. It only checks that two functions exist. Probes that day verified: missing package prints under a result banner with exit zero, missing file exit one, missing flag exit two, empty CSV exit one, header only and duplicate column files accepted with misleading schema, NaN in schema JSON, generated style script writing a proof file, existing generated file silently overwritten, capitalised fence and prose replies breaking execution, and an apostrophe in an error message producing uncompilable generated code.

## Limitations

- No sandbox: generated code has full user permissions, file and network access
- First three data rows sent to the model with real values
- Three row schema inference misdescribes types, dates, duplicates, missing values
- Failures presented under a result banner, usually exit zero
- Error text executed as script, apostrophe breaks compilation
- Narrow fence stripping, five hundred token cap truncates silently
- Fixed generated filename overwrites existing files without warning
- Hardcoded dated model, unpinned dependencies, no approval step
- One existence test only, no execution or schema behaviour tests

## Contributing

See CONTRIBUTING.md. Safety changes come before features.

## License

MIT License. See the `LICENSE` file for details. Copyright holder Shahzad Sial as stated in that file.

Maintainer: Muhammad Rauf. Related AI automation work: https://muhammadrauf.com/ai-solutions/
