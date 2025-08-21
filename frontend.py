import streamlit as st
import pandas as pd
from backend_fin import fetch_transactions, get_aggregations

st.set_page_config(layout="wide")

def display_dashboard():
    """Displays the main dashboard for the app."""
    st.title("💰 Finance: Revenue & Expense Tracker")

    # Business Insights Section
    st.header("📈 Business Insights")
    aggregates = get_aggregations()
    
    col1, col2, col3, col4 = st.columns(4)
    
    # COUNT: Total number of transactions
    total_count = aggregates.get("total_count", 0)
    col1.metric("Total Transactions", total_count)
    
    # SUM: Total Revenue
    total_revenue = aggregates.get("total_revenue", 0)
    col2.metric("Total Revenue", f"₹{total_revenue:,.2f}")
    
    # SUM: Total Expense
    total_expense = aggregates.get("total_expense", 0)
    col3.metric("Total Expense", f"₹{total_expense:,.2f}")
    
    # Net Income
    net_income = total_revenue - total_expense
    col4.metric("Net Income", f"₹{net_income:,.2f}")
    
    st.markdown("---")
    
    # READ & Filtering Section
    st.header("📋 All Transactions")
    
    # Sidebar for filtering and sorting
    st.sidebar.title("Options")
    
    # Filter by transaction type
    transaction_type = st.sidebar.selectbox(
        "Filter by Type",
        ("All", "Revenue", "Expense")
    )
    
    # Sort options
    sort_option = st.sidebar.selectbox(
        "Sort By",
        ("None", "amount", "transaction_date")
    )
    
    # Fetch data from the backend based on selected options
    type_filter = transaction_type if transaction_type != "All" else None
    transactions_list = fetch_transactions(transaction_type=type_filter, sort_by=sort_option)
    
    if transactions_list:
        df = pd.DataFrame(transactions_list)
        st.dataframe(df, use_container_width=True)
    else:
        st.warning("No transactions found. Add some data to the database to see it here.")

if __name__ == "__main__":
    display_dashboard()