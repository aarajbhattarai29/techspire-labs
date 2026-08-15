import psycopg2
import os
from dotenv import load_dotenv

load_dotenv()

def load_data(df):
    """
    Load transformed sales data into PostgreSQL.
    """

    connection = psycopg2.connect(
        host="localhost",
        port="5432",
        database="retail_sales",
        user="postgres",
       password=os.getenv("POSTGRES_PASSWORD")
    )

    cursor = connection.cursor()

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
            ON CONFLICT (transaction_id) DO NOTHING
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

    connection.commit()

    cursor.close()
    connection.close()

    print(f"Loaded {len(df)} records into PostgreSQL.")