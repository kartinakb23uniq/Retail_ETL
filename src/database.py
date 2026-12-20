import sqlite3


def load_data(df):

    connection = sqlite3.connect("data/retail.db")

    try:
        existing_orders = connection.execute(
            "SELECT order_id FROM retail_orders"
        ).fetchall()

        existing_order_ids = {row[0] for row in existing_orders}

        new_data = df[
            ~df["order_id"].isin(existing_order_ids)
        ]

        if not new_data.empty:

            new_data.to_sql(
                "retail_orders",
                connection,
                if_exists="append",
                index=False
            )

            print(f"{len(new_data)} new orders loaded successfully!")

        else:
            print("No new orders to load.")

    finally:
        connection.close()