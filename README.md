# Python-Day-194-CSV-SQLite-ETL-Pipeline
# Python Day 194 – CSV-to-SQLite ETL Pipeline

## Description
A Python ETL pipeline that extracts sales data from a CSV file, validates records, and loads valid data into an SQLite database.

## Features
- Reads sales records from CSV.
- Validates customer names and amounts.
- Rejects invalid and duplicate order IDs.
- Stores valid records in SQLite.
- Generates a rejected-records CSV report.
- Calculates total sales.

## Files
- `etl_pipeline.py`
- `sales.csv`
- `sales.db` (generated)
- `rejected_records.csv` (generated)

## Run
```bash
python etl_pipeline.py
```

## Technologies
- Python
- CSV
- SQLite3
- Exception Handling

## Learning Outcomes
Practiced data extraction, transformation, validation, database loading, and error reporting.
