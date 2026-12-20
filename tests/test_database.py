
import sqlite3
import pandas as pd

from src.database import load_data


def test_incremental_loading_avoids_duplicates(tmp_path, monkeypatch):

    # Create a temporary data folder
    data_folder = tmp_path / "data"
    data_folder.mkdir()

    # Make the test use the temporary folder
    monkeypatch.chdir(tmp_path)

    # Create an initial order
    existing_data = pd.DataFrame({
        "order_id": [1001],
        "order_date": ["2026-01-05"],
        "customer_id": ["C101"],
        "product": ["Laptop"],
        "category": ["Electronics"],
        "quantity": [1],
        "unit_price": [55000],
        "region": ["South"],
        "total_amount": [55000]
    })

    connection = sqlite3.connect("data/retail.db")
    existing_data.to_sql(
        "retail_orders",
        connection,
        if_exists="replace",
        index=False
    )
    connection.close()

    # Incoming data contains one existing and one new order
    incoming_data = pd.DataFrame({
        "order_id": [1001, 1011],
        "order_date": ["2026-01-05", "2026-01-15"],
        "customer_id": ["C101", "C111"],
        "product": ["Laptop", "Printer"],
        "category": ["Electronics", "Electronics"],
        "quantity": [1, 1],
        "unit_price": [55000, 15000],
        "region": ["South", "North"],
        "total_amount": [55000, 15000]
    })

    # Run incremental loading twice
    load_data(incoming_data)
    load_data(incoming_data)

    # Verify database records
    connection = sqlite3.connect("data/retail.db")

    total_orders = connection.execute(
        "SELECT COUNT(*) FROM retail_orders"
    ).fetchone()[0]

    connection.close()

    assert total_orders == 2
