
import time
import os
import psutil
import pandas as pd

from transform import transform_data
from validate import validate_data
from database import load_data


def run_benchmark():

    print("\nStarting Retail ETL Performance Benchmark")

    process = psutil.Process(os.getpid())

    # Measure memory before processing
    memory_before = process.memory_info().rss / (1024 * 1024)

    # Stage 1: Extraction
    start = time.perf_counter()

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

    if os.path.exists(database_path):
        os.remove(database_path)

    start = time.perf_counter()

    load_data(cleaned_df, db_path=database_path)

    loading_time = time.perf_counter() - start

    print(f"Loading time: {loading_time:.4f} seconds")

    # Measure memory after processing
    memory_after = process.memory_info().rss / (1024 * 1024)

    memory_used = memory_after - memory_before

    total_time = (
        extraction_time
        + transformation_time
        + validation_time
        + loading_time
    )

    print("\n========== BENCHMARK RESULTS ==========")
    print(f"Records processed: {len(cleaned_df)}")
    print(f"Total execution time: {total_time:.4f} seconds")
    print(f"Memory before: {memory_before:.2f} MB")
    print(f"Memory after: {memory_after:.2f} MB")
    print(f"Memory difference: {memory_used:.2f} MB")
    print("=======================================")


if __name__ == "__main__":
    run_benchmark()
