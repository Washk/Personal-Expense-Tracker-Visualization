"""
Synthetic Expense Data Generator

This script creates realistic sample expense data
for the Personal Expense Tracker project.
"""

import os
import random
from datetime import datetime, timedelta

import numpy as np
import pandas as pd


# -----------------------------
# Configuration
# -----------------------------

NUMBER_OF_RECORDS = 200
START_DATE = datetime(2026, 1, 1)

CATEGORIES = [
    "Food",
    "Transport",
    "Shopping",
    "Bills",
    "Entertainment",
    "Healthcare",
    "Education",
    "Other",
]

PAYMENT_METHODS = [
    "UPI",
    "Cash",
    "Credit Card",
    "Debit Card",
]

DESCRIPTIONS = {
    "Food": [
        "Lunch",
        "Dinner",
        "Groceries",
        "Breakfast",
        "Restaurant",
    ],
    "Transport": [
        "Bus",
        "Auto",
        "Cab",
        "Fuel",
        "Metro",
    ],
    "Shopping": [
        "Clothes",
        "Shoes",
        "Accessories",
        "Online Shopping",
    ],
    "Bills": [
        "Electricity Bill",
        "Internet Bill",
        "Mobile Recharge",
        "Water Bill",
    ],
    "Entertainment": [
        "Movie",
        "Streaming Subscription",
        "Gaming",
        "Event",
    ],
    "Healthcare": [
        "Medicine",
        "Doctor Consultation",
        "Pharmacy",
    ],
    "Education": [
        "Books",
        "Course",
        "Stationery",
        "Study Material",
    ],
    "Other": [
        "Miscellaneous",
        "Personal Expense",
        "Other Expense",
    ],
}


# -----------------------------
# Generate expense records
# -----------------------------

def generate_expenses(number_of_records):
    """Generate synthetic expense records."""

    records = []

    for _ in range(number_of_records):

        # Generate a random date within approximately 6 months
        random_days = random.randint(0, 180)
        expense_date = START_DATE + timedelta(days=random_days)

        # Select a random category
        category = random.choice(CATEGORIES)

        # Generate a realistic expense amount
        amount = round(np.random.uniform(50, 5000), 2)

        # Select payment method
        payment_method = random.choice(PAYMENT_METHODS)

        # Select description based on category
        description = random.choice(DESCRIPTIONS[category])

        records.append(
            {
                "Date": expense_date.strftime("%Y-%m-%d"),
                "Category": category,
                "Amount": amount,
                "Payment_Method": payment_method,
                "Description": description,
            }
        )

    return pd.DataFrame(records)


# -----------------------------
# Save dataset
# -----------------------------

def main():

    # Generate the data
    expense_df = generate_expenses(NUMBER_OF_RECORDS)

    # Create data folder if it doesn't exist
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data_folder = os.path.join(project_root, "data")

    os.makedirs(data_folder, exist_ok=True)

    # Save CSV file
    output_path = os.path.join(data_folder, "expenses.csv")

    expense_df.to_csv(output_path, index=False)

    print("=" * 50)
    print("PERSONAL EXPENSE TRACKER")
    print("Synthetic Dataset Generator")
    print("=" * 50)

    print(f"\nDataset created successfully!")
    print(f"Number of records: {len(expense_df)}")
    print(f"Saved to: {output_path}")

    print("\nFirst 5 records:")
    print(expense_df.head().to_string(index=False))

    print("\nCategory distribution:")
    print(expense_df["Category"].value_counts())


# -----------------------------
# Run program
# -----------------------------

if __name__ == "__main__":
    main()