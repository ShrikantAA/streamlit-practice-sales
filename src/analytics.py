import pandas as pd

def calculate_kpis(df: pd.DataFrame) -> dict:
    total_revenue = df["revenue"].sum()
    total_orders = df["order_id"].nunique()
    avg_order_value = total_revenue / total_orders if total_orders > 0 else 0

    return {
        "total_revenue": total_revenue,
        "total_orders": total_orders,
        "aov": avg_order_value,
    }

def revenue_by_category(df: pd.DataFrame) -> pd.DataFrame:
    return df.groupby("category", as_index=False)["revenue"].sum().sort_values("revenue", ascending=False)

def monthly_revenue_trend(df: pd.DataFrame) -> pd.DataFrame:
    return df.groupby("month", as_index=False)["revenue"].sum()