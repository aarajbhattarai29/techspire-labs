import logging

from extract import extract_data
from transform import transform_data
from validate import validate_data
from load import load_data


logging.basicConfig(
    filename="logs/pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def run_pipeline():

    logging.info("ETL pipeline started.")

    try:
        # Extract
        df = extract_data("data/raw/sales.csv")
        logging.info(f"Extracted {len(df)} records.")

        # Transform
        df = transform_data(df)
        logging.info(f"Transformed {len(df)} records.")

        # Validate
        df = validate_data(df)
        logging.info("Data validation completed successfully.")

        # Load
        load_data(df)
        logging.info(f"Loaded {len(df)} records into PostgreSQL.")

        logging.info("ETL pipeline completed successfully.")

    except Exception as e:
        logging.error(f"ETL pipeline failed: {e}")
        raise


if __name__ == "__main__":
    run_pipeline()