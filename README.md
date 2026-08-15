Personal Expense Tracker Visualization

A beginner-friendly personal expense tracking and data analytics project built with Python, Pandas, Streamlit, and data visualization tools.

The project takes expense transaction data through a simple data pipeline, cleans and analyzes the data, generates visualizations, and provides an interactive Streamlit dashboard for exploring personal spending.

Project Overview

The Personal Expense Tracker demonstrates a practical end-to-end data analytics workflow:

Generate expense transaction data

Clean and validate the dataset

Analyze spending patterns using Pandas

Create static visualizations

Build an interactive Streamlit dashboard

Filter transactions and generate personalized spending insights

This project is designed as a beginner-friendly portfolio project while following a workflow similar to a small real-world analytics project.

Key Features

Data Processing

Generates a sample expense dataset

Cleans and validates expense data

Checks missing values and duplicate records

Produces a cleaned CSV dataset

Expense Analysis

Total spending

Average expense

Highest individual expense

Spending by category

Category percentage of total spending

Highest spending category

Spending by payment method

Data Visualization

Spending by category

Category spending share

Spending by payment method

Monthly spending trend

Interactive Dashboard

The Streamlit dashboard provides:

Category multiselect filter

Payment method multiselect filter

Date range filter

Clear filters option

Dynamic KPI cards

Interactive spending charts

Monthly spending trend

Payment method analysis

Top 5 individual expenses

Automatically generated spending insights

Category percentage analysis

Filtered transaction table

Download filtered transactions as CSV

Project information section

Technologies Used

Technology

Purpose

Python

Core programming language

Pandas

Data cleaning, analysis, and aggregation

NumPy

Numerical operations

Matplotlib

Static visualizations

Seaborn

Statistical visualizations

Streamlit

Interactive web dashboard

Plotly

Interactive charts

PowerShell

Project execution and environment management

Git & GitHub

Version control and portfolio hosting

Project Structure

Personal-Expense-Tracker-Visualization/
│
├── data/
│   ├── expenses.csv
│   └── cleaned_expenses.csv
│
├── images/
│   ├── spending_by_category.png
│   ├── category_spending_share.png
│   ├── spending_by_payment_method.png
│   └── monthly_spending_trend.png
│
├── outputs/
│   ├── category_analysis.csv
│   └── payment_method_analysis.csv
│
├── src/
│   ├── data_generator.py
│   ├── data_cleaner.py
│   ├── expense_analysis.py
│   └── expense_visualization.py
│
├── app.py
├── requirements.txt
├── .gitignore
└── README.md

Dataset

The cleaned dataset is stored at:

data/cleaned_expenses.csv

The dataset contains the following fields:

Date

Category

Amount

Payment_Method

Description

The current sample dataset contains 200 expense transactions across multiple spending categories and payment methods.

Data Analysis Workflow

The project follows this pipeline:

Raw Expense Data
       ↓
Data Generation
       ↓
Data Cleaning
       ↓
Cleaned CSV
       ↓
Exploratory Analysis
       ↓
Visualizations
       ↓
Streamlit Dashboard

Data Cleaning

The cleaning stage checks:

Dataset structure

Data types

Missing values

Duplicate records

Numeric amount values

Valid transaction information

The cleaned dataset is saved as:

data/cleaned_expenses.csv

Analysis

The analysis script calculates:

Total spending

Average transaction amount

Highest expense

Category-level spending

Category percentage contribution

Highest spending category

Payment-method spending

Analysis outputs are saved in:

outputs/category_analysis.csv
outputs/payment_method_analysis.csv

Interactive Dashboard

Run the Streamlit application with:

streamlit run app.py

The application opens locally in your browser.

Dashboard Layout

Personal Expense Tracker
│
├── Sidebar Filters
│   ├── Category
│   ├── Payment Method
│   └── Date Range
│
├── KPI Cards
│   ├── Total Spending
│   ├── Average Expense
│   ├── Highest Expense
│   └── Number of Transactions
│
├── Spending by Category
│
├── Monthly Spending Trend
│
├── Payment Method Analysis
│
├── Category Percentage
│
├── Top 5 Individual Expenses
│
├── Spending Insights
│
├── Transaction Table
│
└── About This Project

Example Business Questions

This project can answer questions such as:

How much money was spent overall?

Which category consumes the most money?

What percentage of spending comes from each category?

What is the average transaction value?

What was the largest individual expense?

Which payment method accounts for the most spending?

How does spending change month by month?

What are the five largest transactions?

How does spending change after applying filters?

Running the Project Locally

1. Clone the repository

git clone <YOUR-GITHUB-REPOSITORY-URL>

2. Open the project

cd Personal-Expense-Tracker-Visualization

3. Create a virtual environment

python -m venv .venv

4. Activate the virtual environment

Windows PowerShell:

.\.venv\Scripts\Activate.ps1

5. Install dependencies

pip install -r requirements.txt

6. Run the dashboard

streamlit run app.py

Outputs

The project produces both analytical and visual outputs.

CSV Outputs

outputs/category_analysis.csv
outputs/payment_method_analysis.csv

Visualization Outputs

images/spending_by_category.png
images/category_spending_share.png
images/spending_by_payment_method.png
images/monthly_spending_trend.png

Skills Demonstrated

This project demonstrates practical skills in:

Python programming

Pandas

Data cleaning

Exploratory data analysis

Data aggregation

GroupBy operations

Data visualization

Streamlit

Interactive dashboard development

File handling with relative paths

Basic error handling

Git and GitHub workflow

Future Improvements

Possible future enhancements include:

Expense budget tracking

Budget vs actual spending analysis

Year-over-year comparison

More advanced date filters

Exportable reports

User authentication

Database integration

Deployment to Streamlit Community Cloud

Additional financial KPIs

Expense forecasting

Project Purpose

This project was created to practice and demonstrate an end-to-end data analytics workflow, from raw data preparation to interactive dashboard development.

It is especially useful for demonstrating beginner-to-intermediate skills in Python, Pandas, data visualization, and dashboard development.

Author

MD. Washim Khan

Data Analytics | Python | Pandas | Streamlit | Data Visualization

License

This project is intended for educational and portfolio purposes.