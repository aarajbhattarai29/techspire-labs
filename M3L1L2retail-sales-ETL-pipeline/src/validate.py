def validate_data(df):
    """
    Perform basic data quality checks.
    """

    print("\n--- Data Quality Checks ---")

    # Check for missing values
    missing_values = df.isnull().sum()

    if missing_values.sum() == 0:
        print("✓ No missing values found.")
    else:
        print("⚠ Missing values found:")
        print(missing_values[missing_values > 0])

    # Check for duplicate transaction IDs
    duplicate_ids = df["transaction_id"].duplicated().sum()

    if duplicate_ids == 0:
        print("✓ No duplicate transaction IDs found.")
    else:
        print(f"⚠ Found {duplicate_ids} duplicate transaction IDs.")

    # Check for negative quantities
    negative_quantity = (df["quantity"] < 0).sum()

    if negative_quantity == 0:
        print("✓ No negative quantities found.")
    else:
        print(f"⚠ Found {negative_quantity} negative quantities.")

    # Check transaction dates
    if df["transaction_date"].isnull().sum() == 0:
        print("✓ Transaction dates are valid.")

    print("---------------------------\n")

    return df