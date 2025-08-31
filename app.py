import streamlit as st
import pandas as pd

st.set_page_config(page_title="💵 Expense Tracker", page_icon="💵")

st.title("💵 Expense Tracker App")

# Persistent storage file
DATA_FILE = "expenses.csv"

# Load data
try:
    df = pd.read_csv(DATA_FILE)
except FileNotFoundError:
    df = pd.DataFrame(columns=["Category", "Amount", "Notes"])

# Add new expense
with st.form("expense_form", clear_on_submit=True):
    category = st.text_input("Category (e.g. Food, Rent, Travel)")
    amount = st.number_input("Amount (in Rs)", min_value=0.0, step=10.0)
    notes = st.text_input("Notes (optional)")
    submitted = st.form_submit_button("➕ Add Expense")

    if submitted and category and amount > 0:
        new_expense = pd.DataFrame([[category, amount, notes]], columns=["Category", "Amount", "Notes"])
        df = pd.concat([df, new_expense], ignore_index=True)
        df.to_csv(DATA_FILE, index=False)
        st.success("Expense added!")

# Show table of expenses
if not df.empty:
    st.subheader("📊 Expense Records")
    st.dataframe(df, use_container_width=True)

    # Summary by category
    st.subheader("📈 Summary by Category")
    summary = df.groupby("Category")["Amount"].sum().reset_index()
    st.bar_chart(summary.set_index("Category"))

    # Show total
    st.subheader("💰 Total Spent")
    st.write(f"**Rs {df['Amount'].sum():,.2f}**")
else:
    st.info("No expenses recorded yet.")
