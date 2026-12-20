# Retail ETL Pipeline

## Project Overview

A Python-based Retail ETL pipeline that extracts retail order data from CSV files, transforms and validates the data, and loads it into a SQLite database.

The project demonstrates Data Engineering concepts including ETL development, data quality checks, incremental loading, automated testing, logging, SQL analysis, and performance benchmarking.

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
- GitHub Actions

## Project Features

- Extracts retail order data from CSV files.
- Removes duplicate records and missing values.
- Converts order dates into datetime format.
- Calculates total sales for each order.
- Validates missing values, duplicate order IDs, invalid quantities, and invalid prices.
- Uses SQLite for database storage.
- Implements incremental loading to avoid inserting existing order IDs.
- Uses database-level unique index protection.
- Records pipeline execution information and errors using Python logging.
- Performs SQL-based revenue analysis by product and region.
- Includes automated tests using Pytest.
- Runs automated tests through GitHub Actions.
- Generates synthetic datasets for performance benchmarking.

## Project Structure

```text
Retail_ETL/
├── data/
│   ├── raw/
│   ├── processed/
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
│   ├── run_sql.py
│   ├── generate_data.py
│   └── benchmark.py
├── tests/
│   ├── test_transform.py
│   ├── test_validate.py
│   └── test_database.py
├── .github/
│   └── workflows/
│       └── tests.yml
├── .gitignore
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

### 5. Generate synthetic data

```bash
python3 src/generate_data.py
```

### 6. Run the performance benchmark

```bash
python3 src/benchmark.py
```

## Testing

Six automated tests currently cover:

- Sales amount calculation.
- Successful validation of valid data.
- Rejection of invalid quantities.
- Detection of duplicate order IDs.
- Detection of missing values.
- Incremental loading and duplicate avoidance.

## Performance Benchmark

The pipeline was tested using three synthetic dataset sizes.

| Dataset Size | Extraction | Transformation | Validation | Loading | Total |
|---:|---:|---:|---:|---:|---:|
| 10,000 | 0.0084s | 0.0092s | 0.0011s | 0.0222s | 0.0409s |
| 50,000 | 0.0297s | 0.0229s | 0.0040s | 0.1028s | 0.1595s |
| 100,000 | 0.0542s | 0.0389s | 0.0075s | 0.1959s | 0.2964s |

### Observations

- Successfully processed up to 100,000 synthetic retail records.
- Database loading was the most time-consuming stage.
- Execution time increased as dataset size increased.
- All data quality checks passed.

Note: These are preliminary local benchmark results from a Mac. Execution times may vary depending on hardware and system conditions. They are not production performance guarantees.

## Learning Objectives

This project was developed to gain practical experience in Python programming, ETL development, SQL, data validation, database operations, automated testing, pipeline monitoring, and performance measurement.

## Future Improvements

- Add configurable dataset sizes and pipeline parameters.
- Introduce repeated benchmark runs and memory measurements.
- Explore more efficient database loading strategies.
- Add additional data quality rules.
- Explore larger datasets and more advanced ETL tools.
## Memory Benchmark

The pipeline was also evaluated for memory consumption while processing 100,000 synthetic retail records.

| Metric | Result |
|---|---:|
| Records processed | 100,000 |
| Memory before processing | 58.70 MB |
| Memory after processing | 103.89 MB |
| Memory difference | 45.19 MB |
| Total execution time | 0.3001 seconds |

Note: Memory values represent before-and-after process memory snapshots, not peak memory usage. Results are specific to the local execution environment.