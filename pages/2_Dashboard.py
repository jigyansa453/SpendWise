
import streamlit as st
import pandas as pd
from datetime import date
import plotly.express as px

from database.db import get_user, get_transactions
from utils.styles import apply_styles


# =========================================
# PAGE CONFIGURATION
# =========================================

st.set_page_config(
    page_title="SpendWise | Dashboard",
    page_icon="📊",
    layout="wide"
)

apply_styles()


# =========================================
# CHECK USER PROFILE
# =========================================

if "user_id" not in st.session_state or st.session_state.user_id is None:

    st.warning("Please create your profile first.")

    st.page_link(
        "pages/1_Profile.py",
        label="Create Your Profile",
        icon="👤"
    )

    st.stop()


user_id = st.session_state.user_id


# =========================================
# FETCH USER DETAILS
# =========================================

user = get_user(user_id)

if user is None:

    st.error("Profile not found. Please create your profile again.")

    st.stop()


transactions = get_transactions(user_id)


# =========================================
# CONVERT TRANSACTIONS INTO DATAFRAME
# =========================================

df = pd.DataFrame([dict(row) for row in transactions])


# =========================================
# CALCULATE MONTHLY EXPENSES
# =========================================

today = date.today()

current_month = today.month
current_year = today.year


if not df.empty:

    df["date"] = pd.to_datetime(
        df["date"],
        errors="coerce"
    )

    df["amount"] = pd.to_numeric(
        df["amount"],
        errors="coerce"
    ).fillna(0)

    # Remove transactions with invalid dates
    df = df.dropna(subset=["date"])

    # Filter current month's transactions
    current_df = df[
        (df["date"].dt.month == current_month) &
        (df["date"].dt.year == current_year)
    ].copy()

    total_expenses = current_df["amount"].sum()

else:

    current_df = pd.DataFrame()

    total_expenses = 0


# =========================================
# CALCULATE FINANCIAL DETAILS
# =========================================

monthly_income = float(user["monthly_income"])

remaining_balance = monthly_income - total_expenses


if monthly_income > 0:

    spending_percentage = (
        total_expenses / monthly_income
    ) * 100

else:

    spending_percentage = 0


# Progress bar cannot exceed 100%
progress_value = min(
    max(spending_percentage / 100, 0),
    1
)


# =========================================
# DASHBOARD HEADER
# =========================================

st.title("📊 SpendWise Dashboard")

st.caption(
    f"Welcome back, {user['name']}! "
    "Here's your financial overview."
)

st.divider()


# =========================================
# FINANCIAL OVERVIEW
# =========================================

st.subheader("Financial Overview")


# First row
col1, col2 = st.columns(2)

with col1:

    st.metric(
        label="💰 Monthly Income",
        value=f"₹{monthly_income:,.0f}"
    )


with col2:

    st.metric(
        label="💸 Total Expenses",
        value=f"₹{total_expenses:,.0f}"
    )


# Second row
col3, col4 = st.columns(2)

with col3:

    st.metric(
        label="💳 Remaining Balance",
        value=f"₹{remaining_balance:,.0f}"
    )


with col4:

    st.metric(
        label="📈 Money Spent",
        value=f"{spending_percentage:.1f}%"
    )


st.divider()


# =========================================
# MONTHLY SPENDING PROGRESS
# =========================================

st.subheader("Monthly Spending Progress")


st.progress(progress_value)


st.caption(
    f"You have spent {spending_percentage:.1f}% "
    "of your monthly income."
)


if spending_percentage > 100:

    st.warning(
        "Your expenses have exceeded your monthly income."
    )


st.divider()


# =========================================
# RECENT TRANSACTIONS
# =========================================

st.subheader("Recent Transactions")


if not df.empty:

    recent_df = df.sort_values(
        by=["date", "transaction_id"],
        ascending=[False, False]
    ).head(5).copy()

    recent_df["date"] = recent_df["date"].dt.strftime(
        "%d %b %Y"
    )

    recent_df["amount"] = recent_df["amount"].apply(
        lambda amount: f"₹{amount:,.2f}"
    )

    st.dataframe(
        recent_df[
            [
                "title",
                "category",
                "amount",
                "date",
                "payment_method"
            ]
        ],
        use_container_width=True,
        hide_index=True
    )

else:

    st.info(
        "No transactions yet. "
        "Add your first expense to see it here!"
    )


# =========================================
# FOOTER
# =========================================

st.divider()

st.caption(
    "SpendWise | Manage your money smartly."
)


# =========================================
# DAILY SPENDING CHART
# =========================================

st.divider()

st.subheader("Daily Spending Analysis")

if not current_df.empty:

    daily_expenses = (
        current_df.groupby(current_df["date"].dt.date)["amount"]
        .sum()
        .reset_index()
    )

    daily_expenses.columns = ["Date", "Amount"]

    fig_daily = px.bar(
        daily_expenses,
        x="Date",
        y="Amount",
        title="Your Daily Expenses",
        labels={
            "Date": "Date",
            "Amount": "Amount (₹)"
        }
    )

    fig_daily.update_traces(
        marker_color="#55C5A0",
        marker_line_width=0
    )

    fig_daily.update_layout(
        template="plotly_dark",
        paper_bgcolor="#101A24",
        plot_bgcolor="#192734",
        font_color="#E7EEF5",
        title_font_size=20,
        xaxis_title="Date",
        yaxis_title="Amount (₹)"
    )

    st.plotly_chart(
        fig_daily,
        use_container_width=True
    )

else:

    st.info("Add expenses to see your daily spending chart.")
