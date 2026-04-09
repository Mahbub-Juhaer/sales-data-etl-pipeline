# Sales Data ETL Pipeline

## Overview
This project implements an ETL (Extract, Transform, Load) pipeline using Python and PostgreSQL.

## Tech Stack
- Python
- pandas
- PostgreSQL
- psycopg2

## Pipeline Steps

### Extract
Reads raw sales data from CSV file.

### Transform
- Selects relevant columns
- Renames columns
- Converts date format

### Load
- Creates table in PostgreSQL
- Inserts cleaned data
- Prevents duplicate data using overwrite strategy

## Run

```bash
pip install -r requirements.txt
python main.py