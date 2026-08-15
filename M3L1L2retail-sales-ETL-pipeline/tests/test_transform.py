import pandas as pd

from src.transform import transform_data


def test_transform_removes_duplicates():

    data = {
        "transaction_id": ["T001", "T001", "T002"],
        "customer_id": ["C001", "C001", "C002"],
        "product": ["Laptop", "Laptop", "Phone"],
        "province": ["Gauteng", "Gauteng", "Western Cape"],
        "quantity": [1, 1, 2],
        "unit_price": [1000, 1000, 500],
        "transaction_date": [
            "2026-01-01",
            "2026-01-01",
            "2026-01-02"
        ],
        "payment_method": ["Card", "Card", "Cash"],
        "total_sales": [1000, 1000, 1000]
    }

    df = pd.DataFrame(data)

    result = transform_data(df)

    assert len(result) == 2