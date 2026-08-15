import pandas as pd


def transform_data(df):
    """
    Clean and transform sales data.
    """

    # Remove duplicate records
    df = df.drop_duplicates()

    # Remove rows with missing values
    df = df.dropna()

    # Convert transaction date to datetime
    df["transaction_date"] = pd.to_datetime(
        df["transaction_date"]
    )

    # Calculate total sales
    df["total_sales"] = (
        df["quantity"] * df["unit_price"]
    )

    print(f"Transformed {len(df)} records.")

    return df