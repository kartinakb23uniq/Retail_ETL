
import sqlite3


def load_data(df, db_path="data/retail.db"):

    connection = sqlite3.connect(db_path)

    try:
        # Check whether the retail_orders table already exists
        table_exists = connection.execute(
            """
            SELECT name
            FROM sqlite_master
            WHERE type = 'table'
            AND name = 'retail_orders'
            """
        ).fetchone()

        # First-time database load
        if table_exists is None:

            df.to_sql(
                "retail_orders",
                connection,
                if_exists="fail",
                index=False
            )

            connection.execute(
                """
                CREATE UNIQUE INDEX idx_retail_order_id
                ON retail_orders(order_id)
                """
            )

            print(f"{len(df)} orders loaded successfully!")

        else:
            # Add database-level duplicate protection
            connection.execute(
                """
                CREATE UNIQUE INDEX IF NOT EXISTS idx_retail_order_id
                ON retail_orders(order_id)
                """
            )

            # Load incoming data into a temporary staging table
            df.to_sql(
                "incoming_orders",
                connection,
                if_exists="replace",
                index=False
            )

            columns = list(df.columns)
            column_names = ", ".join(columns)

            # Insert only records with new order IDs
            cursor = connection.execute(
                f"""
                INSERT OR IGNORE INTO retail_orders ({column_names})
                SELECT {column_names}
                FROM incoming_orders
                """
            )

            inserted_count = cursor.rowcount

            connection.execute("DROP TABLE incoming_orders")

            if inserted_count > 0:
                print(f"{inserted_count} new orders loaded successfully!")
            else:
                print("No new orders to load.")

        connection.commit()

    finally:
        connection.close()
