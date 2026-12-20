import logging

from extract import extract_data
from transform import transform_data
from validate import validate_data
from database import load_data


# Configure logging
logging.basicConfig(
    filename="data/pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logging.info("ETL pipeline started")

try:
    df = extract_data()
    logging.info("Data extraction completed")

    cleaned_df = transform_data(df)
    logging.info("Data transformation completed")

    is_valid = validate_data(cleaned_df)

    if is_valid:
        cleaned_df.to_csv(
            "data/processed/cleaned_retail_orders.csv",
            index=False
        )

        load_data(cleaned_df)

        logging.info("Data successfully loaded")
    else:
        logging.error("Data validation failed. Data not loaded.")
except Exception as error:
    logging.exception("ETL pipeline failed")
    raise SystemExit(1) from error

logging.info("ETL pipeline execution finished")