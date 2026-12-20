import pandas as pd
from src.transform import transform_data


def test_total_amount_calculation():

    data = {
        "order_id": [1001],
        "order_date": ["2026-01-05"],
        "customer_id": ["C101"],
        "product": ["Laptop"],
        "category": ["Electronics"],
        "quantity": [2],
        "unit_price": [50000],
        "region": ["South"]
    }

    df = pd.DataFrame(data)

    result = transform_data(df)

    assert result["total_amount"].iloc[0] == 100000