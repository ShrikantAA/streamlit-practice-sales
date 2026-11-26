import pandas as pd

def load_and_clean_data(filepath: str) -> pd.DataFrame:
    df = pd.read_csv(filepath)

    # 1. Remove duplicate orders
    df = df.drop_duplicates(subset=["order_id"])

    # 2. Drop rows where revenue is missing
    df = df.dropna(subset=["revenue"])

    # 3. Fix data types
    df["order_date"] = pd.to_datetime(df["order_date"])
    df["revenue"] = df["revenue"].astype(float)
    df["month"] = df["order_date"].dt.strftime("%Y-%m")

    return df