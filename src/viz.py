import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd


def plot_orders_by_hour(df):
    counts = df["hour"].value_counts().sort_index()
    counts.plot(kind="bar")
    plt.title("Orders by Hour")
    plt.xlabel("Hour")
    plt.ylabel("Number of Orders")
    plt.tight_layout()
    plt.show()


def plot_orders_by_day(df):
    order = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
    counts = df["day_of_week"].value_counts().reindex(order)
    counts.plot(kind="bar")
    plt.title("Orders by Day of Week")
    plt.ylabel("Number of Orders")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()


def plot_revenue_by_day(df):
    order = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
    revenue = df.groupby("day_of_week")["total_amount"].sum().reindex(order)
    revenue.plot(kind="bar")
    plt.title("Revenue by Day of Week")
    plt.ylabel("Total Revenue")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()


def plot_hour_day_heatmap(df: pd.DataFrame):
    pivot = df.pivot_table(
        index="day_of_week",
        columns="hour",
        values="transaction_id",
        aggfunc="count"
    )

    order = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
    pivot = pivot.reindex(order)

    plt.figure(figsize=(12, 6))
    sns.heatmap(pivot, cmap="YlOrRd")
    plt.title("Orders Heatmap (Day vs Hour)")
    plt.tight_layout()
    plt.show()


def plot_revenue_heatmap(df: pd.DataFrame):
    pivot = df.pivot_table(
        index="day_of_week",
        columns="hour",
        values="total_amount",
        aggfunc="sum"
    )

    order = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
    pivot = pivot.reindex(order)

    plt.figure(figsize=(12, 6))
    sns.heatmap(pivot, cmap="YlGnBu")
    plt.title("Revenue Heatmap (Day vs Hour)")
    plt.tight_layout()
    plt.show()