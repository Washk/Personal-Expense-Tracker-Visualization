import os
import pandas as pd


def load_data(file_path):
    """Load the expense CSV file."""
    return pd.read_csv(file_path)


def clean_data(df):
    """Clean and prepare the expense dataset."""

    # Convert Date column to datetime
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

    # Convert Amount column to numeric
    df["Amount"] = pd.to_numeric(df["Amount"], errors="coerce")

    # Remove rows with invalid Date or Amount
    df = df.dropna(subset=["Date", "Amount"])

    # Remove duplicate records
    df = df.drop_duplicates()

    # Sort records by date
    df = df.sort_values("Date")

    # Reset index
    df = df.reset_index(drop=True)

    return df


def main():

    print("=" * 60)
    print("PERSONAL EXPENSE TRACKER")
    print("Data Loading and Cleaning")
    print("=" * 60)

    # Project root directory
    project_root = os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
    )

    # Input and output paths
    input_file = os.path.join(
        project_root,
        "data",
        "expenses.csv"
    )

    output_file = os.path.join(
        project_root,
        "data",
        "cleaned_expenses.csv"
    )

    # Load data
    print("\nLoading expense data...")

    df = load_data(input_file)

    print(f"Original rows: {len(df)}")
    print(f"Original columns: {len(df.columns)}")

    # Display columns
    print("\nColumns:")
    print(df.columns.tolist())

    # Display data types
    print("\nData types:")
    print(df.dtypes)

    # Check missing values
    print("\nMissing values:")
    print(df.isnull().sum())

    # Check duplicates
    print("\nDuplicate rows:")
    print(df.duplicated().sum())

    # Clean data
    df = clean_data(df)

    # Save cleaned dataset
    df.to_csv(output_file, index=False)

    print("\n" + "=" * 60)
    print("DATA CLEANING COMPLETED")
    print("=" * 60)

    print(f"\nCleaned rows: {len(df)}")
    print(f"Cleaned columns: {len(df.columns)}")
    print(f"Saved to: {output_file}")

    print("\nFirst 5 cleaned records:")
    print(df.head().to_string(index=False))


if __name__ == "__main__":
    main()