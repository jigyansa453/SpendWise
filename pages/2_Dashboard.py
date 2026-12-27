
import streamlit as st
import pandas as pd
from datetime import date

from database.db import get_user, get_transactions
from utils.styles import apply_styles

# =====================================
# PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="Dashboard | SpendWise",
    page_icon="📊",
    layout="wide"
)

apply_styles()

# =====================================
# CHECK USER LOGIN
# =====================================

if "user_id" not in st.session_state or st.session_state.user_id is None:
    st.warning("Please create your profile first.")
    st.page_link("pages/1_Profile.py", label="Create Profile")
    st.stop()

user_id = st.session_state.user_id

# =====================================
# FETCH USER DATA
# =====================================

user = get_user(user_id)

if user is None:
    st.error("Profile not found. Please create your profile again.")
    st.stop()

transactions = get_transactions(user_id)

# Convert database rows into DataFrame
df = pd.DataFrame([dict(row) for row in transactions])

# =====================================
# CALCULATE MONTHLY EXPENSES
# =====================================

today = date.today()
current_month = today.month
current_year = today.year

if not df.empty:

    df["date"] = pd.to_datetime(df["date"])

    current_df = df[
        (df["date"].dt.month == current_month) &
        (df["date"].dt.year == current_year)
    ]

    total_expenses = current_df["amount"].sum()

else:
    current_df = pd.DataFrame()
    total_expenses = 0

monthly_income = user["monthly_income"]
remaining_balance = monthly_income - total_expenses

if monthly_income > 0:
    spending_percentage = (total_expenses / monthly_income) * 100
else:
    spending_percentage = 0

# =====================================
# DASHBOARD HEADER
# =====================================

st.title("📊 Dashboard")
st.caption(f"Welcome back, {user['name']}! Here's your financial overview.")

st.divider()

# =====================================
# FINANCIAL METRICS
# =====================================

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Monthly Income",
        f"₹{monthly_income:,.2f}"
    )

with col2:
    st.metric(
        "Total Expenses",
        f"₹{total_expenses:,.2f}"
    )

with col3:
    st.metric(
        "Remaining Balance",
        f"₹{remaining_balance:,.2f}"
    )

with col4:
    st.metric(
        "Money Spent",
        f"{spending_percentage:.1f}%"
    )

st.divider()

# =====================================
# SPENDING PROGRESS
# =====================================

st.subheader("Monthly Spending Progress")

st.progress(
    min(spending_percentage / 100, 1.0)
)

st.caption(
    f"You have spent {spending_percentage:.1f}% "
    "of your monthly income."
)

# =====================================
# RECENT TRANSACTIONS
# =====================================

st.divider()

st.subheader("Recent Transactions")

if not df.empty:

    recent_df = df.head(5).copy()

    recent_df["date"] = recent_df["date"].dt.strftime("%d %b %Y")

    st.dataframe(
        recent_df[
            ["title", "category", "amount", "date", "payment_method"]
        ],
        use_container_width=True,
        hide_index=True
    )

else:
    st.info("No transactions yet. Add your first expense!")

