import pandas as pd
from src.validate import validate_data


def test_valid_data_passes_validation():

    data = {
        "order_id": [1001],
        "order_date": ["2026-01-05"],
        "customer_id": ["C101"],
        "product": ["Laptop"],
        "category": ["Electronics"],
        "quantity": [2],
        "unit_price": [50000],
        "region": ["South"],
        "total_amount": [100000]
    }

    df = pd.DataFrame(data)

    result = validate_data(df)

    assert result == True


def test_invalid_quantity_fails_validation():

    data = {
        "order_id": [1002],
        "order_date": ["2026-01-06"],
        "customer_id": ["C102"],
        "product": ["Mouse"],
        "category": ["Accessories"],
        "quantity": [0],
        "unit_price": [500],
        "region": ["West"],
        "total_amount": [0]
    }

    df = pd.DataFrame(data)

    result = validate_data(df)

    assert result == False
def test_duplicate_order_ids_fail_validation():

    data = {
        "order_id": [1001, 1001],
        "order_date": ["2026-01-05", "2026-01-06"],
        "customer_id": ["C101", "C102"],
        "product": ["Laptop", "Mouse"],
        "category": ["Electronics", "Accessories"],
        "quantity": [1, 2],
        "unit_price": [55000, 500],
        "region": ["South", "West"],
        "total_amount": [55000, 1000]
    }

    df = pd.DataFrame(data)

    result = validate_data(df)

    assert result == False


def test_missing_values_fail_validation():

    data = {
        "order_id": [1001],
        "order_date": ["2026-01-05"],
        "customer_id": ["C101"],
        "product": [None],
        "category": ["Electronics"],
        "quantity": [1],
        "unit_price": [55000],
        "region": ["South"],
        "total_amount": [55000]
    }

    df = pd.DataFrame(data)

    result = validate_data(df)

    assert result == False