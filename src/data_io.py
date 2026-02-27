import pandas as pd

def load_transactions(path: str) -> pd.DataFrame:
    """
    Load transactions from a CSV file and parse datetime
    """
    df = pd.read_csv(path)
    df['order_datetime'] = pd.to_datetime(df['order_datetime'])
    df['total_amount'] = pd.to_numeric(df['total_amount'], errors='coerce')

    return df