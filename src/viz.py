import matplotlib.pyplot as plt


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