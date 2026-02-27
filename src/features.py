import pandas as pd


def add_time_features(df: pd.DataFrame) -> pd.DataFrame:
    df["hour"] = df["order_datetime"].dt.hour
    df["date"] = df["order_datetime"].dt.date
    df["month"] = df["order_datetime"].dt.to_period("M").astype(str)
    df["is_weekend"] = df["order_datetime"].dt.weekday >= 5
    return df


def add_basket_features(df: pd.DataFrame) -> pd.DataFrame:
    df["items_list"] = df["items"].astype(str).str.split(",")
    df["basket_size"] = df["items_list"].apply(len)
    return df