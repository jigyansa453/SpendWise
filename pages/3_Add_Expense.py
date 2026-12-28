
import streamlit as st
from datetime import date

from database.db import add_transaction, get_user
from utils.styles import apply_styles


# =========================================
# PAGE CONFIGURATION
# =========================================

st.set_page_config(
    page_title="Add Expense | SpendWise",
    page_icon="💸",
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
        label="Create Profile"
    )

    st.stop()


user_id = st.session_state.user_id

user = get_user(user_id)

if user is None:
    st.error("Profile not found.")
    st.stop()


# =========================================
# PAGE HEADER
# =========================================

st.title("💸 Add New Expense")

st.caption(
    "Record your spending and keep track of your money."
)

st.divider()


# =========================================
# EXPENSE FORM
# =========================================

st.subheader("Expense Details")

with st.form("expense_form"):

    expense_title = st.text_input(
        "What did you spend on?",
        placeholder="Example: Lunch, Books, Bus ticket"
    )

    col1, col2 = st.columns(2)

    with col1:

        amount = st.number_input(
            "Amount (₹)",
            min_value=0.0,
            value=0.0,
            step=10.0
        )

    with col2:

        expense_date = st.date_input(
            "Expense Date",
            value=date.today(),
            max_value=date.today()
        )

    col3, col4 = st.columns(2)

    with col3:

        category = st.selectbox(
            "Expense Category",
            [
                "Food",
                "Transport",
                "Education",
                "Shopping",
                "Entertainment",
                "Housing",
                "Bills",
                "Healthcare",
                "Other"
            ]
        )

    with col4:

        payment_method = st.selectbox(
            "Payment Method",
            [
                "Cash",
                "UPI",
                "Debit Card",
                "Credit Card",
                "Net Banking",
                "Other"
            ]
        )

    notes = st.text_area(
        "Additional Notes (Optional)",
        placeholder="Add any extra details..."
    )

    submitted = st.form_submit_button(
        "➕ Add Expense",
        use_container_width=True
    )


# =========================================
# SAVE EXPENSE
# =========================================

if submitted:

    if not expense_title.strip():

        st.error("Please enter an expense name.")

    elif amount <= 0:

        st.error("Please enter an amount greater than zero.")

    else:

        try:

            transaction_id = add_transaction(
                user_id=user_id,
                title=expense_title.strip(),
                amount=amount,
                category=category,
                date=str(expense_date),
                payment_method=payment_method,
                notes=notes.strip()
            )

            st.success("Expense added successfully! 🎉")

            st.write(f"Transaction ID: {transaction_id}")

            st.metric(
                "Recently Added Expense",
                f"₹{amount:,.2f}"
            )

        except Exception as e:

            st.error(f"Unable to save expense: {e}")


# =========================================
# NAVIGATION
# =========================================

st.divider()

st.subheader("What's Next?")

col1, col2 = st.columns(2)

with col1:

    if st.button("📊 View Dashboard", use_container_width=True):

        st.switch_page("pages/2_Dashboard.py")

with col2:

    if st.button("📜 View Expense History", use_container_width=True):

        st.switch_page("pages/4_Expense_History.py")
