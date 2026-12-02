import sqlite3
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path


PROJECT_DIR = Path(__file__).resolve().parent
DB_PATH = PROJECT_DIR / "spending.db"
CHARTS_DIR = PROJECT_DIR / "charts"

REQUIRED_COLUMNS = [
    "date",
    "category",
    "item",
    "quantity",
    "amount",
    "shop",
    "payment_method",
]

CATEGORIES = {"Food", "Household"}
SHOPS = {"Lidl", "Tesco", "SuperValu", "Dunnes", "IKEA", "Amazon"}
PAYMENT_METHODS = {"Cash", "Card", "Unknown"}


def load_data():
    if not DB_PATH.exists():
        raise FileNotFoundError(
            f"Database not found: {DB_PATH}. Run main.py first to load the CSV."
        )

    try:
        with sqlite3.connect(DB_PATH) as connection:
            df = pd.read_sql_query("""
                SELECT date, category, item, quantity, amount, shop, payment_method
                FROM spending
                ORDER BY date, id
            """, connection)
    except sqlite3.Error as error:
        raise ValueError(f"Could not load the spending table: {error}") from error

    if list(df.columns) != REQUIRED_COLUMNS:
        raise ValueError("The spending table columns do not match the required format.")

    df = df[REQUIRED_COLUMNS].copy()

    text_columns = ["category", "item", "shop", "payment_method"]
    for column in text_columns:
        df[column] = (
            df[column]
            .astype("string")
            .str.strip()
        )

    df["date"] = pd.to_datetime(df["date"], format="%Y-%m-%d", errors="coerce")
    df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")
    df["amount"] = pd.to_numeric(df["amount"], errors="coerce")

    invalid_rows = (
        df[REQUIRED_COLUMNS].isna().any(axis=1)
        | (df["quantity"] <= 0)
        | (df["quantity"] % 1 != 0)
        | (df["amount"] <= 0)
        | (df["category"] == "")
        | (df["item"] == "")
        | (df["shop"] == "")
        | (~df["category"].isin(CATEGORIES))
        | (~df["shop"].isin(SHOPS))
        | (~df["payment_method"].isin(PAYMENT_METHODS))
    )

    if invalid_rows.any():
        raise ValueError(f"Database contains {invalid_rows.sum()} invalid row(s).")

    df["quantity"] = df["quantity"].astype(int)
    return df


def print_analysis(df):
    print("\n====== SPENDING TRACKER ANALYSIS ======")

    print("\n--- GENERAL STATISTICS ---")
    print(f"Purchase records: {len(df)}")
    print(f"Items recorded: {df['quantity'].sum()}")
    print(f"Total spending: €{df['amount'].sum():.2f}")
    print(f"Average amount per record: €{df['amount'].mean():.2f}")
    print(f"Most expensive purchase: €{df['amount'].max():.2f}")
    print(f"Cheapest purchase: €{df['amount'].min():.2f}")
    print(f"First date: {df['date'].min().date()}")
    print(f"Last date: {df['date'].max().date()}")

    print("\n--- SPENDING BY SHOP ---")
    shop_spending = df.groupby("shop")["amount"].agg(["sum", "count"])
    shop_spending = shop_spending.sort_values("sum", ascending=False)
    for shop, row in shop_spending.iterrows():
        print(f"{shop}: €{row['sum']:.2f} ({int(row['count'])} records)")

    print("\n--- SPENDING BY CATEGORY ---")
    category_spending = df.groupby("category")["amount"].sum().sort_values(ascending=False)
    for category, total in category_spending.items():
        print(f"{category}: €{total:.2f}")

    print("\n--- SPENDING BY PAYMENT METHOD ---")
    payment_spending = df.groupby("payment_method")["amount"].agg(["sum", "count"])
    payment_spending = payment_spending.sort_values("sum", ascending=False)
    for method, row in payment_spending.iterrows():
        print(f"{method}: €{row['sum']:.2f} ({int(row['count'])} records)")

    print("\n--- DAILY SPENDING ---")
    daily_spending = df.groupby(df["date"].dt.date)["amount"].sum().sort_index()
    for purchase_date, total in daily_spending.items():
        print(f"{purchase_date}: €{total:.2f}")

    print("\n--- TOP 10 MOST EXPENSIVE PURCHASES ---")
    top_purchases = df.nlargest(10, "amount")
    print(
        top_purchases[["date", "item", "quantity", "shop", "amount"]]
        .to_string(index=False, formatters={"amount": lambda value: f"€{value:.2f}"})
    )


def save_charts(df):
    CHARTS_DIR.mkdir(parents=True, exist_ok=True)

    shop_spending = df.groupby("shop")["amount"].sum().sort_values(ascending=False)
    plt.figure(figsize=(10, 6))
    shop_spending.plot(kind="bar")
    plt.title("Total Spending by Shop")
    plt.xlabel("Shop")
    plt.ylabel("Amount (€)")
    plt.xticks(rotation=35, ha="right")
    plt.tight_layout()
    plt.savefig(CHARTS_DIR / "spending_by_shop.png", dpi=150)
    plt.close()

    category_spending = df.groupby("category")["amount"].sum().sort_values(ascending=False)
    plt.figure(figsize=(10, 6))
    category_spending.plot(kind="bar")
    plt.title("Total Spending by Category")
    plt.xlabel("Category")
    plt.ylabel("Amount (€)")
    plt.xticks(rotation=35, ha="right")
    plt.tight_layout()
    plt.savefig(CHARTS_DIR / "spending_by_category.png", dpi=150)
    plt.close()

    daily_spending = df.groupby(df["date"].dt.date)["amount"].sum().sort_index()
    plt.figure(figsize=(11,6))
    daily_spending.plot(kind="line", marker="o")
    plt.title("Daily Spending")
    plt.xlabel("Date")
    plt.ylabel("Amount (€)")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig(CHARTS_DIR / "daily_spending.png", dpi=150)
    plt.close()

    payment_spending = df.groupby("payment_method")["amount"].sum().sort_values(ascending=False)
    plt.figure(figsize=(8, 5))
    payment_spending.plot(kind="bar")
    plt.title("Spending by Payment Method")
    plt.xlabel("Payment Method")
    plt.ylabel("Amount (€)")
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig(CHARTS_DIR / "payment_methods.png", dpi=150)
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
