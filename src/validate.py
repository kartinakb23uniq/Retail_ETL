def validate_data(df):

    errors = []

    if df.isnull().sum().sum() > 0:
        errors.append("Missing values found")

    if df["order_id"].duplicated().any():
        errors.append("Duplicate order IDs found")

    if (df["quantity"] <= 0).any():
        errors.append("Invalid quantity found")

    if (df["unit_price"] <= 0).any():
        errors.append("Invalid price found")

    if errors:
        print("Data validation failed:")
        for error in errors:
            print(error)
        return False

    print("All data quality checks passed!")
    return True