import pandas as pd

df = pd.read_csv("data/raw/sales.csv")

print(df)
print("First 5 rows:")
print(df.head())

print("\nDataset shape:")
print(df.shape)

print("\nColumn names:")
print(df.columns)

print("\nData types:")
print(df.dtypes)

df["transaction_date"] = pd.to_datetime(df["transaction_date"])
print("\nData types after transformation:")
print(df.dtypes)

print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate rows:")
print(df[df.duplicated()])

print("\nNumber of duplicate rows:")
print(df.duplicated().sum())

df = df.drop_duplicates()

print("\nShape after removing duplicates:")
print(df.shape)

print("\nInvalid quantities:")
print(df[df["quantity"] <= 0])

df = df[df["quantity"] > 0]

print("\nShape after removing invalid quantities:")
print(df.shape)


# STEP 12: Handle missing province values

print("\nRows with missing province:")
print(df[df["province"].isnull()])

df["province"] = df["province"].fillna("Unknown")

print("\nMissing values after cleaning:")
print(df.isnull().sum())


# STEP 13: Standardise province names

print("\nProvinces before standardisation:")
print(df["province"].unique())

df["province"] = df["province"].str.title()

print("\nProvinces after standardisation:")
print(df["province"].unique())

df = df[df["quantity"] > 0]

print("\nShape after removing invalid quantities:")
print(df.shape)


# STEP 12: Handle missing province values

print("\nRows with missing province:")
print(df[df["province"].isnull()])

df["province"] = df["province"].fillna("Unknown")

print("\nMissing values after cleaning:")
print(df.isnull().sum())


# STEP 13: Standardise province names

print("\nProvinces before standardisation:")
print(df["province"].unique())

df["province"] = df["province"].str.title()

print("\nProvinces after standardisation:")
print(df["province"].unique())

# STEP 14: Calculate total sales

df["total_sales"] = df["quantity"] * df["unit_price"]

print("\nData with total sales:")
print(df[["transaction_id", "product", "quantity", "unit_price", "total_sales"]])

# STEP 15: Validate total sales calculation

df["calculated_total"] = df["quantity"] * df["unit_price"]

print("\nChecking total sales calculation:")
print(df[["transaction_id", "total_sales", "calculated_total"]])

print("\nAre all total sales calculations correct?")
print((df["total_sales"] == df["calculated_total"]).all())

df = df.drop(columns=["calculated_total"])

total_revenue = df["total_sales"].sum()

print("\nTotal Revenue:")
print(total_revenue)

average_transaction = df["total_sales"].mean()

print("\nAverage Transaction Value:")
print(average_transaction)

highest_transaction = df["total_sales"].max()

print("\nHighest Transaction:")
print(highest_transaction)

# STEP 18: Data quality checks

required_columns = [
    "transaction_id",
    "customer_id",
    "product",
    "quantity",
    "unit_price",
    "transaction_date",
    "payment_method"
]

print("\nMissing values in required columns:")

for column in required_columns:
    missing = df[column].isnull().sum()
    print(f"{column}: {missing}")

    print("\nDuplicate transaction IDs:")
print(df["transaction_id"].duplicated().sum())

print("\nInvalid quantities:")
print((df["quantity"] <= 0).sum())

print("\nInvalid prices:")
print((df["unit_price"] <= 0).sum())

data_quality_passed = (
    df["transaction_id"].notnull().all()
    and df["customer_id"].notnull().all()
    and df["product"].notnull().all()
    and (df["quantity"] > 0).all()
    and (df["unit_price"] > 0).all()
    and df["transaction_date"].notnull().all()
    and df["payment_method"].notnull().all()
    and df["transaction_id"].is_unique
)

print("\nData quality check:")
print(data_quality_passed)

# STEP 20: Save cleaned data

output_file = "data/processed/clean_sales.csv"

df.to_csv(output_file, index=False)

print(f"\nClean data saved to: {output_file}")