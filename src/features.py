import pandas as pd
from collections import Counter


def add_time_features(df: pd.DataFrame) -> pd.DataFrame:
    df["hour"] = df["order_datetime"].dt.hour
    df["date"] = df["order_datetime"].dt.date
    df["month"] = df["order_datetime"].dt.month
    df["week_number"] = df["order_datetime"].dt.isocalendar().week
    df["is_weekend"] = df["order_datetime"].dt.weekday >= 5
    return df


def add_basket_features(df: pd.DataFrame) -> pd.DataFrame:
    df["items_list"] = df["items"].astype(str).str.split(",")
    df["basket_size"] = df["items_list"].apply(len)
    return df


def add_category_counts(df, menu_lookup):
    """
    menu_lookup: dict of item_name -> category
    """
    def count_categories(items):
        counter = Counter(menu_lookup.get(i, "unknown") for i in items)
        return pd.Series(counter)

    category_df = df["items_list"].apply(count_categories).fillna(0)
    category_df.columns = [f"num_{c}" for c in category_df.columns]

    df = pd.concat([df, category_df], axis=1)
    return df


def add_high_value_flag(df):
    threshold = df["total_amount"].quantile(0.75)
    df["is_high_value"] = df["total_amount"] > threshold
    return df