"""
Personal Expense Tracker - Data Visualization

This script creates charts from the cleaned expense dataset.
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path


# ---------------------------------------------------------
# 1. Load cleaned data
# ---------------------------------------------------------

def load_data(project_root):
    """Load the cleaned expense dataset."""

    file_path = project_root / "data" / "cleaned_expenses.csv"

    df = pd.read_csv(file_path)

    # Convert Date column to datetime
    df["Date"] = pd.to_datetime(df["Date"])

    return df


# ---------------------------------------------------------
# 2. Create output folder
# ---------------------------------------------------------

def create_output_folder(project_root):
    """Create the images folder if it doesn't exist."""

    images_folder = project_root / "images"

    images_folder.mkdir(exist_ok=True)

    return images_folder


# ---------------------------------------------------------
# 3. Category spending bar chart
# ---------------------------------------------------------

def create_category_bar_chart(df, images_folder):
    """Create a bar chart showing spending by category."""

    category_spending = (
        df.groupby("Category")["Amount"]
        .sum()
        .sort_values(ascending=False)
    )

    plt.figure(figsize=(10, 6))

    sns.barplot(
        x=category_spending.values,
        y=category_spending.index
    )

    plt.title("Total Spending by Category")
    plt.xlabel("Total Spending (₹)")
    plt.ylabel("Category")

    plt.tight_layout()

    output_file = images_folder / "spending_by_category.png"

    plt.savefig(output_file, dpi=300)

    plt.close()

    print(f"Saved: {output_file}")


# ---------------------------------------------------------
# 4. Category percentage pie chart
# ---------------------------------------------------------

def create_category_pie_chart(df, images_folder):
    """Create a pie chart showing category spending percentage."""

    category_spending = (
        df.groupby("Category")["Amount"]
        .sum()
        .sort_values(ascending=False)
    )

    plt.figure(figsize=(9, 9))

    plt.pie(
        category_spending.values,
        labels=category_spending.index,
        autopct="%1.1f%%",
        startangle=90
    )

    plt.title("Share of Total Spending by Category")

    plt.tight_layout()

    output_file = images_folder / "category_spending_share.png"

    plt.savefig(output_file, dpi=300)

    plt.close()

    print(f"Saved: {output_file}")


# ---------------------------------------------------------
# 5. Payment method bar chart
# ---------------------------------------------------------

def create_payment_method_chart(df, images_folder):
    """Create a bar chart showing spending by payment method."""

    payment_spending = (
        df.groupby("Payment_Method")["Amount"]
        .sum()
        .sort_values(ascending=False)
    )

    plt.figure(figsize=(9, 6))

    sns.barplot(
        x=payment_spending.index,
        y=payment_spending.values
    )

    plt.title("Spending by Payment Method")
    plt.xlabel("Payment Method")
    plt.ylabel("Total Spending (₹)")

    plt.xticks(rotation=0)

    plt.tight_layout()

    output_file = images_folder / "spending_by_payment_method.png"

    plt.savefig(output_file, dpi=300)

    plt.close()

    print(f"Saved: {output_file}")


# ---------------------------------------------------------
# 6. Monthly spending trend
# ---------------------------------------------------------

def create_monthly_trend_chart(df, images_folder):
    """Create a line chart showing monthly spending."""

    # Create a Month column
    df["Month"] = df["Date"].dt.to_period("M")

    monthly_spending = (
        df.groupby("Month")["Amount"]
        .sum()
    )

    # Convert period values to strings for the chart
    monthly_labels = monthly_spending.index.astype(str)

    plt.figure(figsize=(10, 6))

    plt.plot(
        monthly_labels,
        monthly_spending.values,
        marker="o"
    )

    plt.title("Monthly Spending Trend")
    plt.xlabel("Month")
    plt.ylabel("Total Spending (₹)")

    plt.grid(True, alpha=0.3)

    plt.tight_layout()

    output_file = images_folder / "monthly_spending_trend.png"

    plt.savefig(output_file, dpi=300)

    plt.close()

    print(f"Saved: {output_file}")


# ---------------------------------------------------------
# 7. Main program
# ---------------------------------------------------------

def main():
    """Run the complete visualization process."""

    # Find project root
    project_root = Path(__file__).resolve().parent.parent

    print()
    print("=" * 60)
    print("       PERSONAL EXPENSE TRACKER")
    print("            DATA VISUALIZATION")
    print("=" * 60)

    # Load dataset
    df = load_data(project_root)

    print()
    print(f"Dataset loaded successfully!")
    print(f"Number of records: {len(df)}")

    # Create images folder
    images_folder = create_output_folder(project_root)

    print()
    print("Creating visualizations...")
    print()

    # Create charts
    create_category_bar_chart(
        df,
        images_folder
    )

    create_category_pie_chart(
        df,
        images_folder
    )

    create_payment_method_chart(
        df,
        images_folder
    )

    create_monthly_trend_chart(
        df,
        images_folder
    )

    print()
    print("=" * 60)
    print("VISUALIZATION COMPLETED SUCCESSFULLY!")
    print("=" * 60)


# ---------------------------------------------------------
# Run program
# ---------------------------------------------------------

if __name__ == "__main__":
    main()