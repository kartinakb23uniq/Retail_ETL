# Retail ETL Pipeline

## Project Overview

A Python-based Retail ETL pipeline that extracts retail order data from CSV files, transforms and validates the data, and loads it into a SQLite database.

The project demonstrates fundamental Data Engineering concepts, including data transformation, data quality checks, automated testing, logging, SQL analysis, and incremental data loading.

## Architecture

CSV Source Data → Extract → Transform → Validate → Incremental Load → SQLite Database → SQL Analysis

## Technology Stack

- Python 3.9
- Pandas
- SQLite
- SQL
- Pytest
- Python Logging
- Git and GitHub

## Project Features

- Extracts retail order data from CSV files.
- Removes duplicate records and missing values.
- Converts order dates into datetime format.
- Calculates total sales for each order.
- Validates data for missing values, duplicate order IDs, invalid quantities, and invalid prices.
- Loads new orders into SQLite while skipping existing order IDs.
- Records pipeline execution information and errors using Python logging.
- Performs SQL-based revenue analysis by product and region.
- Includes automated tests using Pytest.

## Project Structure

```text
Retail_ETL/
├── data/
│   ├── raw/
│   ├── processed/
│   ├── retail.db
│   └── pipeline.log
├── docs/
├── sql/
│   └── analysis.sql
├── src/
│   ├── main.py
│   ├── extract.py
│   ├── transform.py
│   ├── validate.py
│   ├── database.py
│   └── run_sql.py
├── tests/
│   ├── test_transform.py
│   ├── test_validate.py
│   └── test_database.py
└── README.md
```

## How to Run the Project

### 1. Install dependencies

```bash
python3 -m pip install pandas pytest
```

### 2. Run the ETL pipeline

```bash
python3 src/main.py
```

### 3. Run SQL analysis

```bash
python3 src/run_sql.py
```

### 4. Run automated tests

```bash
python3 -m pytest tests/ -v
```

## Testing

Automated tests currently cover:

- Sales amount calculation.
- Successful validation of valid data.
- Rejection of invalid quantities.
- Incremental loading and duplicate avoidance.

## Sample Dataset

The project uses synthetic retail order data containing order IDs, dates, customers, products, categories, quantities, unit prices, and regions.

## Learning Objectives

This project was developed to gain practical experience in Python programming, ETL development, SQL, data validation, database operations, automated testing, and pipeline monitoring.

## Future Improvements

- Improve database-level duplicate protection.
- Add more comprehensive data quality rules.
- Implement robust error handling and recovery.
- Add configurable pipeline parameters.
- Introduce CI/CD automation.
- Explore larger datasets and pipeline performance measurements.