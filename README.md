# Data Quality Validation Framework

A Python-based framework to validate and clean structured datasets.

## Features

- Missing value detection
- Duplicate detection
- Invalid datatype detection
- Automated report generation
- SQL-based analysis

## Tech Stack

- Python
- Pandas for data validation and cleaning
- SQLite for storing and querying customer data
- SQL for data analysis
- Python standard library (`csv`, `sqlite3`, and `pathlib`)
- Git

## Execution Walkthrough

### 1. Open the project folder

Open PowerShell and move to the project directory:

```powershell
cd "C:\Users\Dhanush P\OneDrive\Documents\ML Journey\ML Projects\Data-Quality-Framework"
```

### 2. Create a virtual environment

Create an isolated Python environment for this project:

```powershell
python -m venv .venv
```

Activate it:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

Install the packages listed in `requirements.txt`:

```powershell
python -m pip install -r requirements.txt
```

The project currently requires Pandas. SQLite and the modules `csv`, `sqlite3`, and `pathlib` are included with Python.

### 4. Move into the source folder

The validation, cleaning, and report scripts use paths relative to the `src` folder:

```powershell
cd src
```

### 5. Validate the sample data

Run the validation script:

```powershell
python validation.py
```

This checks total records, missing values, duplicate rows, and invalid age values.

### 6. Clean the data

Run the cleaning script:

```powershell
python cleaning.py
```

This removes duplicates, fills missing names and emails, converts invalid ages, fills missing ages with the mean, and creates:

```text
data/cleaned_customer_data.csv
```

### 7. Generate the quality report

Run the report generator:

```powershell
python report_generator.py
```

The generated report is saved to:

```text
reports/report.txt
```

### 8. Run all SQL analysis queries

Run the SQLite query runner:

```powershell
python run_query.py
```

The runner loads `data/sample_customer_data.csv` into a SQLite table named `customers`, reads every statement from `sql/analysis_queries.sql`, and executes them in order. It creates the database at:

```text
data/customers.db
```

The SQL analysis includes customer count, average salary, maximum salary, minimum salary, and customer counts grouped by age.

### 9. Run the complete workflow again

To rerun the project after changing the sample data, execute these commands from the `src` folder:

```powershell
python validation.py
python cleaning.py
python report_generator.py
python run_query.py
```

## Future Enhancements

- Power BI Dashboard
- Streamlit UI
- Automated Email Reports