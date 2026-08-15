"""Personal Expense Tracker - Streamlit Dashboard.

Run from the project root:
    streamlit run app.py
"""

from pathlib import Path

import pandas as pd
import streamlit as st

try:
    import plotly.express as px
    PLOTLY_AVAILABLE = True
except ImportError:
    PLOTLY_AVAILABLE = False

PROJECT_DIR = Path(__file__).resolve().parent
DATA_FILE = PROJECT_DIR / "data" / "cleaned_expenses.csv"


def format_rupees(value):
    """Format a number as Indian Rupees."""
    return f"₹{value:,.2f}"


@st.cache_data
def load_data():
    """Load, validate, and lightly prepare the cleaned CSV."""
    if not DATA_FILE.exists():
        raise FileNotFoundError(f"Dataset not found: {DATA_FILE}")

    df = pd.read_csv(DATA_FILE)

    expected_columns = [
        "Date", "Category", "Amount", "Payment_Method", "Description"
    ]
    missing_columns = [c for c in expected_columns if c not in df.columns]
    if missing_columns:
        raise ValueError(
            "The dataset is missing these required columns: "
            + ", ".join(missing_columns)
        )

    # Convert dates and amounts. Invalid values become NaN.
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    df["Amount"] = pd.to_numeric(df["Amount"], errors="coerce")

    # Remove rows that cannot be used for analysis.
    df = df.dropna(subset=["Date", "Amount"]).copy()

    # Make text columns safe for filtering and grouping.
    for column in ["Category", "Payment_Method", "Description"]:
        df[column] = df[column].fillna("Unknown").astype(str)

    return df


def filter_data(df, selected_categories, selected_payment_methods, date_range):
    """Apply category, payment method, and date filters."""
    filtered_df = df.copy()

    if selected_categories:
        filtered_df = filtered_df[
            filtered_df["Category"].isin(selected_categories)
        ]

    if selected_payment_methods:
        filtered_df = filtered_df[
            filtered_df["Payment_Method"].isin(selected_payment_methods)
        ]

    if isinstance(date_range, (tuple, list)) and len(date_range) == 2:
        start_date, end_date = date_range
        filtered_df = filtered_df[
            (filtered_df["Date"].dt.date >= start_date)
            & (filtered_df["Date"].dt.date <= end_date)
        ]

    return filtered_df


def calculate_kpis(df):
    """Calculate the dashboard KPIs for the filtered data."""
    if df.empty:
        return 0, 0, 0, 0

    return (
        df["Amount"].sum(),
        df["Amount"].mean(),
        df["Amount"].max(),
        len(df),
    )


def create_category_chart(df):
    """Create category spending data/chart, sorted high to low."""
    data = (
        df.groupby("Category", as_index=False)["Amount"]
        .sum()
        .rename(columns={"Amount": "Total Spending"})
        .sort_values("Total Spending", ascending=False)
    )

    if PLOTLY_AVAILABLE:
        fig = px.bar(
            data,
            x="Category",
            y="Total Spending",
            title="Spending by Category",
            labels={"Total Spending": "Spending (₹)"},
            text_auto=".2f",
        )
        fig.update_layout(height=430)
        return fig

    return data.set_index("Category")["Total Spending"]


def create_monthly_chart(df):
    """Create monthly spending trend data/chart."""
    data = df.copy()
    data["Month"] = data["Date"].dt.to_period("M").astype(str)
    data = (
        data.groupby("Month", as_index=False)["Amount"]
        .sum()
        .rename(columns={"Amount": "Total Spending"})
        .sort_values("Month")
    )

    if PLOTLY_AVAILABLE:
        fig = px.line(
            data,
            x="Month",
            y="Total Spending",
            title="Monthly Spending Trend",
            markers=True,
            labels={"Total Spending": "Spending (₹)"},
        )
        fig.update_layout(height=430)
        return fig

    return data.set_index("Month")["Total Spending"]


def create_payment_method_chart(df):
    """Create payment-method spending data/chart."""
    data = (
        df.groupby("Payment_Method", as_index=False)["Amount"]
        .sum()
        .rename(columns={"Amount": "Total Spending"})
        .sort_values("Total Spending", ascending=False)
    )

    if PLOTLY_AVAILABLE:
        fig = px.bar(
            data,
            x="Payment_Method",
            y="Total Spending",
            title="Spending by Payment Method",
            labels={"Total Spending": "Spending (₹)"},
            text_auto=".2f",
        )
        fig.update_layout(height=400)
        return fig

    return data.set_index("Payment_Method")["Total Spending"]


def create_category_percentage_chart(df):
    """Create category percentage share chart/data."""
    data = (
        df.groupby("Category", as_index=False)["Amount"]
        .sum()
        .rename(columns={"Amount": "Total Spending"})
    )
    total = data["Total Spending"].sum()
    data["Percentage"] = data["Total Spending"].div(total).mul(100)
    data = data.sort_values("Percentage", ascending=False)

    if PLOTLY_AVAILABLE:
        fig = px.pie(
            data,
            names="Category",
            values="Total Spending",
            hole=0.45,
            title="Category Spending Share",
        )
        fig.update_traces(textposition="inside", textinfo="percent+label")
        fig.update_layout(height=430)
        return fig

    return data.set_index("Category")["Percentage"]


def create_top_expenses(df):
    """Return the five largest transactions."""
    columns = [
        "Date", "Category", "Amount", "Payment_Method", "Description"
    ]
    return df[columns].nlargest(5, "Amount").copy()


def generate_insights(df):
    """Generate simple rule-based insights with Pandas; no AI/API."""
    if df.empty:
        return ["There are no transactions in the selected period."]

    category_totals = df.groupby("Category")["Amount"].sum()
    highest_category = category_totals.idxmax()
    highest_category_amount = category_totals.max()
    most_used_payment = df["Payment_Method"].value_counts().idxmax()

    return [
        f"Your highest spending category is {highest_category}.",
        f"You spent {format_rupees(highest_category_amount)} on {highest_category}.",
        f"Your average transaction is {format_rupees(df['Amount'].mean())}.",
        f"{most_used_payment} is your most-used payment method.",
        f"You have {len(df)} transactions in the selected period.",
    ]


def main():
    """Build and display the Streamlit dashboard."""
    st.set_page_config(
        page_title="Personal Expense Tracker",
        page_icon="₹",
        layout="wide",
    )

    st.title("Personal Expense Tracker")
    st.caption("Interactive dashboard for analyzing personal spending.")

    # Load data safely and show a friendly error when something is wrong.
    try:
        df = load_data()
    except FileNotFoundError:
        st.error(
            "CSV file not found. Make sure data/cleaned_expenses.csv "
            "exists in the project."
        )
        st.stop()
    except ValueError as error:
        st.error(str(error))
        st.stop()
    except Exception as error:
        st.error(f"Could not load the dataset: {error}")
        st.stop()

    if df.empty:
        st.warning("The dataset is empty. Please check the CSV file.")
        st.stop()

    min_date = df["Date"].min().date()
    max_date = df["Date"].max().date()

    # ----------------------------- SIDEBAR FILTERS -----------------
    st.sidebar.header("Filters")

    # Reset widget values, then rerun the app.
    if st.sidebar.button("Clear Filters", use_container_width=True):
        st.session_state["category_filter"] = sorted(df["Category"].unique())
        st.session_state["payment_filter"] = sorted(df["Payment_Method"].unique())
        st.session_state["date_filter"] = (min_date, max_date)
        st.rerun()

    categories = sorted(df["Category"].unique().tolist())
    payment_methods = sorted(df["Payment_Method"].unique().tolist())

    selected_categories = st.sidebar.multiselect(
        "Category",
        options=categories,
        default=categories,
        key="category_filter",
    )

    selected_payment_methods = st.sidebar.multiselect(
        "Payment Method",
        options=payment_methods,
        default=payment_methods,
        key="payment_filter",
    )

    selected_date_range = st.sidebar.date_input(
        "Date Range",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date,
        key="date_filter",
    )

    filtered_df = filter_data(
        df,
        selected_categories,
        selected_payment_methods,
        selected_date_range,
    )

    if filtered_df.empty:
        st.warning(
            "No transactions match the selected filters. "
            "Try changing the filters or click 'Clear Filters'."
        )
        st.stop()

    # ----------------------------- KPIs ----------------------------
    total, average, highest, count = calculate_kpis(filtered_df)
    st.subheader("Financial Overview")
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Spending", format_rupees(total))
    col2.metric("Average Expense", format_rupees(average))
    col3.metric("Highest Expense", format_rupees(highest))
    col4.metric("Number of Transactions", f"{count:,}")

    st.divider()

    # ----------------------------- CHARTS --------------------------
    left, right = st.columns(2)
    with left:
        st.subheader("Spending by Category")
        chart = create_category_chart(filtered_df)
        if PLOTLY_AVAILABLE:
            st.plotly_chart(chart, use_container_width=True)
        else:
            st.bar_chart(chart)

    with right:
        st.subheader("Monthly Spending Trend")
        chart = create_monthly_chart(filtered_df)
        if PLOTLY_AVAILABLE:
            st.plotly_chart(chart, use_container_width=True)
        else:
            st.line_chart(chart)

    left, right = st.columns(2)
    with left:
        st.subheader("Spending by Payment Method")
        chart = create_payment_method_chart(filtered_df)
        if PLOTLY_AVAILABLE:
            st.plotly_chart(chart, use_container_width=True)
        else:
            st.bar_chart(chart)

    with right:
        st.subheader("Category Percentage")
        chart = create_category_percentage_chart(filtered_df)
        if PLOTLY_AVAILABLE:
            st.plotly_chart(chart, use_container_width=True)
        else:
            st.bar_chart(chart)

    # ----------------------------- INSIGHTS ------------------------
    st.subheader("Spending Insights")
    for insight in generate_insights(filtered_df):
        st.info(insight)

    # ----------------------------- TOP 5 ---------------------------
    st.subheader("Top 5 Individual Expenses")
    top_expenses = create_top_expenses(filtered_df)
    top_expenses["Date"] = top_expenses["Date"].dt.strftime("%Y-%m-%d")
    top_expenses["Amount"] = top_expenses["Amount"].map(format_rupees)
    st.dataframe(top_expenses, use_container_width=True, hide_index=True)

    # ----------------------------- DOWNLOAD ------------------------
    st.subheader("Download Data")
    download_df = filtered_df.copy()
    download_df["Date"] = download_df["Date"].dt.strftime("%Y-%m-%d")
    csv_data = download_df.to_csv(index=False).encode("utf-8")
    st.download_button(
        "Download Filtered Transactions",
        data=csv_data,
        file_name="filtered_expenses.csv",
        mime="text/csv",
    )

    # ----------------------------- TRANSACTIONS --------------------
    st.subheader("Expense Transactions")
    transaction_table = filtered_df.sort_values("Date", ascending=False).copy()
    transaction_table["Date"] = transaction_table["Date"].dt.strftime("%Y-%m-%d")
    st.dataframe(transaction_table, use_container_width=True, hide_index=True)

    # ----------------------------- ABOUT ---------------------------
    st.divider()
    with st.expander("About This Project"):
        st.write(
            "Personal Expense Tracker is a beginner-friendly data analytics "
            "project built using Python, Pandas, Streamlit, and data "
            "visualization techniques."
        )
        st.write("The project demonstrates:")
        st.markdown(
            "- Data generation\n"
            "- Data cleaning\n"
            "- Exploratory data analysis\n"
            "- Data aggregation\n"
            "- Data visualization\n"
            "- Interactive dashboard development"
        )


if __name__ == "__main__":
    main()
