
import time
import os

from extract import extract_data
from transform import transform_data
from validate import validate_data
from database import load_data


def run_benchmark():

    print("\nStarting Retail ETL Performance Benchmark")

    # Stage 1: Extraction
    start = time.perf_counter()

    import pandas as pd
    df = pd.read_csv("data/raw/retail_orders_large.csv")

    extraction_time = time.perf_counter() - start

    print(f"Extraction time: {extraction_time:.4f} seconds")

    # Stage 2: Transformation
    start = time.perf_counter()

    cleaned_df = transform_data(df)

    transformation_time = time.perf_counter() - start

    print(f"Transformation time: {transformation_time:.4f} seconds")

    # Stage 3: Validation
    start = time.perf_counter()

    is_valid = validate_data(cleaned_df)

    validation_time = time.perf_counter() - start

    print(f"Validation time: {validation_time:.4f} seconds")

    if not is_valid:
        raise ValueError("Data validation failed!")

    # Stage 4: Database loading
    database_path = "data/retail_benchmark.db"

    # Start with a fresh benchmark database
    if os.path.exists(database_path):
        os.remove(database_path)

    start = time.perf_counter()

    load_data(cleaned_df, db_path=database_path)

    loading_time = time.perf_counter() - start

    print(f"Loading time: {loading_time:.4f} seconds")

    total_time = (
        extraction_time
        + transformation_time
        + validation_time
        + loading_time
    )

    print("\n========== BENCHMARK RESULTS ==========")
    print(f"Records processed: {len(cleaned_df)}")
    print(f"Total execution time: {total_time:.4f} seconds")
    print("=======================================")


if __name__ == "__main__":
    run_benchmark()
