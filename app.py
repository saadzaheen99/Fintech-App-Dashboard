

import streamlit as st
import pandas as pd
from datetime import date

st.set_page_config(
    page_title="Personal Expense Tracker",
    page_icon="💰",
    layout="wide"
)

st.title("💰 Personal Expense Tracker")
st.caption("Manage your income and expenses easily.")

if "transactions" not in st.session_state:
    st.session_state.transactions = pd.DataFrame(
        columns=["Date", "Type", "Category", "Description", "Amount"]
    )

categories = [
    "Food", "Transport", "Shopping", "Bills",
    "Education", "Health", "Entertainment",
    "Salary", "Business", "Other"
]

st.sidebar.header("Add Transaction")

with st.sidebar.form("expense_form"):
    transaction_date = st.date_input("Date", date.today())
    transaction_type = st.selectbox("Type", ["Expense", "Income"])
    category = st.selectbox("Category", categories)
    description = st.text_input("Description")
    amount = st.number_input("Amount (PKR)", min_value=0.0)

    submit = st.form_submit_button("Add Transaction")

    if submit:
        if amount > 0:
            new_data = pd.DataFrame([{
                "Date": pd.to_datetime(transaction_date),
                "Type": transaction_type,
                "Category": category,
                "Description": description or category,
                "Amount": amount
            }])

            st.session_state.transactions = pd.concat(
                [st.session_state.transactions, new_data],
                ignore_index=True
            )
            st.success("Transaction added!")
        else:
            st.error("Enter an amount greater than zero.")

df = st.session_state.transactions.copy()

income = df.loc[df["Type"] == "Income", "Amount"].sum()
expenses = df.loc[df["Type"] == "Expense", "Amount"].sum()
balance = income - expenses

st.header("Financial Dashboard")

c1, c2, c3 = st.columns(3)

c1.metric("Total Income", f"PKR {income:,.2f}")
c2.metric("Total Expenses", f"PKR {expenses:,.2f}")
c3.metric("Remaining Balance", f"PKR {balance:,.2f}")

st.divider()

tab1, tab2, tab3 = st.tabs([
    "Dashboard", "Transactions", "Monthly Report"
])

with tab1:
    st.subheader("Expense Analysis")

    expense_df = df[df["Type"] == "Expense"]

    if not expense_df.empty:
        category_data = expense_df.groupby(
            "Category"
        )["Amount"].sum()

        st.bar_chart(category_data)
    else:
        st.info("No expenses recorded yet.")

with tab2:
    st.subheader("Transaction History")

    st.dataframe(df, use_container_width=True)

    if not df.empty:
        st.download_button(
            "Download CSV Report",
            df.to_csv(index=False),
            "expense_report.csv",
            "text/csv"
        )

with tab3:
    st.subheader("Monthly Report")

    if not df.empty:
        df["Month"] = df["Date"].dt.to_period("M").astype(str)

        monthly = df.pivot_table(
            index="Month",
            columns="Type",
            values="Amount",
            aggfunc="sum",
            fill_value=0
        )

        st.dataframe(monthly, use_container_width=True)
        st.bar_chart(monthly)
    else:
        st.info("No monthly data available.")

st.caption("Personal Expense Tracker | Python + Streamlit")

