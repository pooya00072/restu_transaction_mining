import pandas as pd

def load_transactions(path: str) -> pd.DataFrame:
    """
    Load transactions from a CSV file and parse datetime
    """
    df = pd.read_csv(path)
    df['order_datetime'] = pd.to_datetime(df['order_datetime'])
    df['total_amount'] = pd.to_numeric(df['total_amount'], errors='coerce')

    return df


def load_menu(path: str):
    """
    Load menu dataset and return:
    - menu DataFrame
    - item -> category lookup
    - item -> price lookup
    """
    menu_df = pd.read_csv(path)

    item_to_category = dict(zip(menu_df["name"], menu_df["category"]))
    item_to_price = dict(zip(menu_df["name"], menu_df["price"]))

    return menu_df, item_to_category, item_to_price