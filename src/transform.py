import pandas as pd

def transform_data(df):

    # Remove duplicate records
    df = df.drop_duplicates()

    # Remove rows with missing values
    df = df.dropna()

    # Convert order_date to date format
    df["order_date"] = pd.to_datetime(df["order_date"])

    # Calculate total sales
    df["total_amount"] = df["quantity"] * df["unit_price"]

    print("Data transformed successfully!")

    return df
