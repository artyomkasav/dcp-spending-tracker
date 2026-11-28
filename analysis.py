
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path


PROJECT_DIR = Path(__file__).resolve().parent
CSV_PATH = PROJECT_DIR / "data" / "spendings.csv"
CHARTS_DIR = PROJECT_DIR / "charts"

REQUIRED_COLUMNS = [
    "date", "category", "item", "amount",
    "shop", "need_want", "payment_method"
]


def load_data():
    if not CSV_PATH.exists():
        raise FileNotFoundError("spendings.csv not found")

    df = pd.read_csv(CSV_PATH)

    for column in REQUIRED_COLUMNS:
        if column not in df.columns:
            raise ValueError(f"Missing column: {column}")

    df = df[REQUIRED_COLUMNS].copy()

    text_columns = ["category", "item", "shop", "need_want", "payment_method"]

    for column in text_columns:
        df[column] = df[column].astype("string").str.strip()

    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df["amount"] = pd.to_numeric(df["amount"], errors="coerce")

    invalid_rows = (
        df.isna().any(axis=1)
        | (df["amount"] <= 0)
        | (~df["need_want"].isin(["Need", "Want"]))
        | (~df["payment_method"].isin(["Cash", "Revolut", "PTSB"]))
        | (df["category"] == "")
        | (df["item"] == "")
        | (df["shop"] == "")
    )

    if invalid_rows.any():
        print(f"Excluded {invalid_rows.sum()} invalid rows.")

    df = df[~invalid_rows].copy()

    if df.empty:
        raise ValueError("No valid purchase records found.")

    shop_names = {
        "ikea": "IKEA",
        "amazon": "Amazon",
        "woodies": "Woodies",
        "zara": "Zara",
        "lidl": "Lidl",
        "aldi": "Aldi",
        "tesco": "Tesco",
        "supervalu": "SuperValu",
        "gino's": "Gino's",
        "dunnes": "Dunnes"
    }

    df["shop"] = df["shop"].str.lower().map(shop_names).fillna(df["shop"])

    return df


def print_analysis(df):
    print("\n====== SPENDING TRACKER ANALYSIS ======")

    print("\n--- GENERAL STATISTICS ---")
    print(f"Number of purchases: {len(df)}")
    print(f"Total spending: €{df['amount'].sum():.2f}")
    print(f"Average purchase: €{df['amount'].mean():.2f}")
    print(f"Most expensive purchase: €{df['amount'].max():.2f}")
    print(f"Cheapest purchase: €{df['amount'].min():.2f}")
    print(f"First date: {df['date'].min().date()}")
    print(f"Last date: {df['date'].max().date()}")

    print("\n--- SPENDING BY SHOP ---")
    print(df.groupby("shop")["amount"].sum().sort_values(ascending=False))

    print("\n--- SPENDING BY CATEGORY ---")
    print(df.groupby("category")["amount"].sum().sort_values(ascending=False))

    print("\n--- NEEDS VS WANTS ---")
    print(df.groupby("need_want")["amount"].sum())

    print("\n--- SPENDING BY PAYMENT METHOD ---")
    print(df.groupby("payment_method")["amount"].sum())

    print("\n--- DAILY SPENDING ---")
    print(df.groupby(df["date"].dt.date)["amount"].sum())

    print("\n--- TOP 10 MOST EXPENSIVE PURCHASES ---")
    print(df.nlargest(10, "amount")[["date", "item", "shop", "amount"]].to_string(index=False))


def save_charts(df):
    CHARTS_DIR.mkdir(parents=True, exist_ok=True)

    charts = [
        ("shop", "Total Spending by Shop", "bar", "spending_by_shop.png"),
        ("category", "Total Spending by Category", "bar", "spending_by_category.png"),
        ("need_want", "Needs vs Wants", "pie", "needs_vs_wants.png"),
        ("date", "Daily Spending", "line", "daily_spending.png"),
        ("payment_method", "Spending by Payment Method", "bar", "payment_methods.png")
    ]

    for column, title, chart_type, filename in charts:
        if column == "date":
            data = df.groupby(df["date"].dt.date)["amount"].sum()
        else:
            data = df.groupby(column)["amount"].sum()

        data = data.sort_values(ascending=False) if chart_type != "line" else data.sort_index()

        plt.figure(figsize=(10, 6))

        if chart_type == "pie":
            data.plot(kind="pie", autopct="%1.1f%%", startangle=90)
            plt.ylabel("")
        else:
            data.plot(kind=chart_type, marker="o" if chart_type == "line" else None)
            plt.xlabel(column)
            plt.ylabel("Amount (€)")

        plt.title(title)
        plt.xticks(rotation=35, ha="right")
        plt.tight_layout()
        plt.savefig(CHARTS_DIR / filename, dpi=150)
        plt.close()

    print(f"\nCharts saved in: {CHARTS_DIR}")


def main():
    try:
        df = load_data()
        print_analysis(df)
        save_charts(df)
    except (FileNotFoundError, ValueError, pd.errors.ParserError) as error:
        print(f"Analysis could not be completed: {error}")


if __name__ == "__main__":
    main()
