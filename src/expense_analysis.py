"""
Personal Expense Tracker - Expense Analysis

This script analyzes the cleaned expense dataset using Pandas.
"""

import pandas as pd
from pathlib import Path


# ---------------------------------------------------------
# 1. Load the cleaned dataset
# ---------------------------------------------------------

def load_data(project_root):
    """Load the cleaned expense CSV file."""

    file_path = project_root / "data" / "cleaned_expenses.csv"

    df = pd.read_csv(file_path)

    return df


# ---------------------------------------------------------
# 2. Calculate basic financial statistics
# ---------------------------------------------------------

def calculate_basic_statistics(df):
    """Calculate total, average, and highest expense."""

    total_spending = df["Amount"].sum()
    average_expense = df["Amount"].mean()
    highest_expense = df["Amount"].max()

    return total_spending, average_expense, highest_expense


# ---------------------------------------------------------
# 3. Analyze spending by category
# ---------------------------------------------------------

def analyze_categories(df, total_spending):
    """Calculate spending and percentage for each category."""

    category_analysis = (
        df.groupby("Category")["Amount"]
        .sum()
        .reset_index()
    )

    # Rename the Amount column
    category_analysis = category_analysis.rename(
        columns={"Amount": "Total_Spending"}
    )

    # Sort from highest spending to lowest spending
    category_analysis = category_analysis.sort_values(
        by="Total_Spending",
        ascending=False
    )

    # Calculate percentage of total spending
    category_analysis["Percentage_of_Total"] = (
        category_analysis["Total_Spending"]
        / total_spending
        * 100
    )

    return category_analysis


# ---------------------------------------------------------
# 4. Analyze spending by payment method
# ---------------------------------------------------------

def analyze_payment_methods(df):
    """Calculate total spending for each payment method."""

    payment_analysis = (
        df.groupby("Payment_Method")["Amount"]
        .sum()
        .reset_index()
    )

    # Rename the Amount column
    payment_analysis = payment_analysis.rename(
        columns={"Amount": "Total_Spending"}
    )

    # Sort from highest spending to lowest spending
    payment_analysis = payment_analysis.sort_values(
        by="Total_Spending",
        ascending=False
    )

    return payment_analysis


# ---------------------------------------------------------
# 5. Print financial summary
# ---------------------------------------------------------

def print_summary(
    df,
    total_spending,
    average_expense,
    highest_expense,
    category_analysis,
    payment_analysis
):
    """Print a clear financial summary."""

    highest_category = category_analysis.iloc[0]["Category"]
    highest_category_amount = category_analysis.iloc[0]["Total_Spending"]

    print()
    print("=" * 60)
    print("           PERSONAL EXPENSE TRACKER")
    print("                FINANCIAL SUMMARY")
    print("=" * 60)

    print(f"Number of expenses       : {len(df)}")
    print(f"Total spending           : ₹{total_spending:,.2f}")
    print(f"Average expense          : ₹{average_expense:,.2f}")
    print(f"Highest individual cost  : ₹{highest_expense:,.2f}")

    print()
    print("-" * 60)
    print("HIGHEST SPENDING CATEGORY")
    print("-" * 60)

    print(f"Category                 : {highest_category}")
    print(f"Amount spent             : ₹{highest_category_amount:,.2f}")

    print()
    print("-" * 60)
    print("SPENDING BY CATEGORY")
    print("-" * 60)

    print(
        category_analysis.to_string(index=False)
    )

    print()
    print("-" * 60)
    print("SPENDING BY PAYMENT METHOD")
    print("-" * 60)

    print(
        payment_analysis.to_string(index=False)
    )

    print()
    print("=" * 60)


# ---------------------------------------------------------
# 6. Save analysis results
# ---------------------------------------------------------

def save_results(
    category_analysis,
    payment_analysis,
    project_root
):
    """Save analysis results as CSV files."""

    output_folder = project_root / "outputs"

    # Create outputs folder if it does not exist
    output_folder.mkdir(exist_ok=True)

    # Save category analysis
    category_file = output_folder / "category_analysis.csv"

    category_analysis.to_csv(
        category_file,
        index=False
    )

    # Save payment method analysis
    payment_file = output_folder / "payment_method_analysis.csv"

    payment_analysis.to_csv(
        payment_file,
        index=False
    )

    print()
    print("Analysis files saved successfully!")
    print(f"Category analysis : {category_file}")
    print(f"Payment analysis  : {payment_file}")


# ---------------------------------------------------------
# 7. Main program
# ---------------------------------------------------------

def main():
    """Run the complete expense analysis."""

    # Find the project directory.
    # This script is located inside the src folder,
    # so the project root is one level above it.
    project_root = Path(__file__).resolve().parent.parent

    print()
    print("=" * 60)
    print("          PERSONAL EXPENSE ANALYSIS")
    print("=" * 60)

    # Load data
    df = load_data(project_root)

    print()
    print(f"Dataset loaded successfully!")
    print(f"Number of records: {len(df)}")

    # Calculate basic statistics
    (
        total_spending,
        average_expense,
        highest_expense
    ) = calculate_basic_statistics(df)

    # Analyze categories
    category_analysis = analyze_categories(
        df,
        total_spending
    )

    # Analyze payment methods
    payment_analysis = analyze_payment_methods(df)

    # Print summary
    print_summary(
        df,
        total_spending,
        average_expense,
        highest_expense,
        category_analysis,
        payment_analysis
    )

    # Save results
    save_results(
        category_analysis,
        payment_analysis,
        project_root
    )


# ---------------------------------------------------------
# Run the program
# ---------------------------------------------------------

if __name__ == "__main__":
    main()