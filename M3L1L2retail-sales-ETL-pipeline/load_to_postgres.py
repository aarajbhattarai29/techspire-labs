import pandas as pd
import psycopg2
import os

# 1. Load the cleaned CSV
df = pd.read_csv("data/processed/clean_sales.csv")

# 2. Connect to PostgreSQL
connection = psycopg2.connect(
    host="localhost",
    port="5432",
    database="retail_sales",
    user="postgres",
   password=os.getenv("POSTGRES_PASSWORD")
)

cursor = connection.cursor()

print("Connected to PostgreSQL!")

# 3. Insert each row into the sales table
for _, row in df.iterrows():

    cursor.execute("""
        INSERT INTO sales (
            transaction_id,
            customer_id,
            product,
            province,
            quantity,
            unit_price,
            transaction_date,
            payment_method,
            total_sales
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
    """, (
        row["transaction_id"],
        row["customer_id"],
        row["product"],
        row["province"],
        row["quantity"],
        row["unit_price"],
        row["transaction_date"],
        row["payment_method"],
        row["total_sales"]
    ))

# 4. Save the changes
connection.commit()

print(f"{len(df)} records loaded successfully!")

# 5. Close the connection
cursor.close()
connection.close()

print("Database connection closed.")