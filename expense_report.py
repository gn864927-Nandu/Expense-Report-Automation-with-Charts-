import pandas as pd
import matplotlib.pyplot as plt
import argparse
import os

def create_report(input_file):

    # Read CSV file
    df = pd.read_csv(input_file)

    total_rows = len(df)

    # Convert amount into numeric
    df["amount"] = pd.to_numeric(
        df["amount"], errors="coerce"
    )

    # Skip missing and negative amounts
    invalid = df["amount"].isna() | (df["amount"] < 0)

    skipped = invalid.sum()

    df = df[~invalid].copy()

    # Convert date
    df["date"] = pd.to_datetime(
        df["date"], errors="coerce"
    )

    df = df.dropna(subset=["date", "category"])

    # Extract month
    df["month"] = df["date"].dt.to_period("M").astype(str)

    # Monthly spending
    monthly = df.groupby("month")["amount"].sum()

    print("\nMonthly Spending:")
    print(monthly)

    # Category spending
    category = df.groupby("category")["amount"].sum()

    print("\nCategory Spending:")
    print(category)

    # Three largest expenses each month
    print("\nTop 3 Expenses:")

    for month, group in df.groupby("month"):

        print("\nMonth:", month)

        top = group.nlargest(3, "amount")

        print(top[["category", "amount", "note"]])

    # Create output folders
    os.makedirs("charts", exist_ok=True)

    # Bar chart
    plt.figure(figsize=(8, 5))

    category.plot(kind="bar")

    plt.title("Category Wise Spending")
    plt.xlabel("Category")
    plt.ylabel("Amount")

    plt.tight_layout()

    plt.savefig("charts/category_totals.png")

    plt.close()

    # Line chart
    plt.figure(figsize=(8, 5))

    monthly.plot(kind="line", marker="o")

    plt.title("Monthly Spending")
    plt.xlabel("Month")
    plt.ylabel("Amount")

    plt.grid(True)

    plt.tight_layout()

    plt.savefig("charts/monthly_spending.png")

    plt.close()

    # Save summary
    with open("expense_summary.txt", "w") as file:

        file.write("EXPENSE REPORT\n")

        file.write("\nTotal Rows: " + str(total_rows))

        file.write("\nSkipped Rows: " + str(skipped))

        file.write("\nValid Rows: " + str(len(df)))

        file.write("\n\nMONTHLY TOTALS\n")

        file.write(monthly.to_string())

        file.write("\n\nCATEGORY TOTALS\n")

        file.write(category.to_string())

        file.write("\n\nTOP 3 EXPENSES EACH MONTH\n")

        for month, group in df.groupby("month"):

            file.write("\n" + month + "\n")

            file.write(
                group.nlargest(3, "amount")
                [["category", "amount", "note"]]
                .to_string(index=False)
            )

    print("\nTotal Rows:", total_rows)
    print("Skipped Rows:", skipped)
    print("Valid Rows:", len(df))

    print("\nReport generated successfully!")


# Command line argument
if __name__ == "__main__":

    parser = argparse.ArgumentParser()

    parser.add_argument("input_file")

    args = parser.parse_args()

    create_report(args.input_file)