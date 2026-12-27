
import streamlit as st

from database.db import (
    add_user,
    get_user,
    add_recurring_expense,
    get_recurring_expenses
)

# =====================================
# PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="Create Profile | SpendWise",
    page_icon="👤",
    layout="wide"
)

from utils.styles import apply_styles

apply_styles()

# =====================================
# PAGE HEADING
# =====================================

st.markdown(
    '<div class="main-title">Create Your Profile 👋</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Let us understand your financial lifestyle.</div>',
    unsafe_allow_html=True
)

st.write("")

# =====================================
# CHECK WHETHER USER EXISTS
# =====================================

if "user_id" not in st.session_state:
    st.session_state.user_id = None

# =====================================
# REGISTRATION FORM
# =====================================

if st.session_state.user_id is None:

    st.subheader("Personal Information")

    with st.form("registration_form"):

        name = st.text_input(
            "Full Name",
            placeholder="Enter your name"
        )

        age_group = st.selectbox(
            "Age Group",
            [
                "13-17",
                "18-24",
                "25-34",
                "35-44",
                "45+"
            ]
        )

        occupation = st.radio(
            "What describes you?",
            ["Student", "Working"],
            horizontal=True
        )

        income_label = (
            "Monthly Pocket Money (₹)"
            if occupation == "Student"
            else "Monthly Salary (₹)"
        )

        monthly_income = st.number_input(
            income_label,
            min_value=0.0,
            value=0.0,
            step=500.0
        )

        submitted = st.form_submit_button(
            "Create My Profile →",
            use_container_width=True
        )

        if submitted:

            if not name.strip():

                st.error("Please enter your name.")

            elif monthly_income <= 0:

                st.error("Please enter a valid monthly amount.")

            else:

                try:

                    user_id = add_user(
                        name,
                        age_group,
                        occupation,
                        monthly_income
                    )

                    st.session_state.user_id = user_id

                    st.success(
                        f"Welcome to SpendWise, {name}!"
                    )

                    st.rerun()

                except Exception as e:

                    st.error(f"Something went wrong: {e}")


# =====================================
# RECURRING EXPENSE SECTION
# =====================================

else:

    user = get_user(st.session_state.user_id)

    st.success(
        f"Welcome, {user['name']}! Your profile is saved."
    )

    st.subheader("Your Monthly Financial Commitments")

    st.write(
        "Add expenses that you regularly need to pay. "
        "These are commitments, not automatically recorded payments."
    )

    with st.form("recurring_form"):

        expense_name = st.text_input(
            "Expense Name",
            placeholder="Example: Hostel Rent"
        )

        amount = st.number_input(
            "Monthly Amount (₹)",
            min_value=0.0,
            value=0.0,
            step=100.0
        )

        category = st.selectbox(
            "Category",
            [
                "Housing",
                "Education",
                "EMI",
                "Bills",
                "Transport",
                "Other"
            ]
        )

        due_date = st.number_input(
            "Due Day of Month",
            min_value=1,
            max_value=31,
            value=5
        )

        add_commitment = st.form_submit_button(
            "Add Recurring Expense",
            use_container_width=True
        )

        if add_commitment:

            if not expense_name.strip():

                st.error("Please enter an expense name.")

            elif amount <= 0:

                st.error("Please enter an amount greater than zero.")

            else:

                try:

                    add_recurring_expense(
                        st.session_state.user_id,
                        expense_name,
                        amount,
                        category,
                        int(due_date)
                    )

                    st.success("Recurring expense saved!")

                    st.rerun()

                except Exception as e:

                    st.error(f"Error: {e}")

    # =====================================
    # DISPLAY SAVED RECURRING EXPENSES
    # =====================================

    st.divider()

    st.subheader("Your Saved Commitments")

    expenses = get_recurring_expenses(
        st.session_state.user_id
    )

    if expenses:

        for expense in expenses:

            col1, col2, col3 = st.columns(3)

            col1.write(expense["expense_name"])

            col2.write(
                f"₹{expense['amount']:,.2f}"
            )

            col3.write(
                f"Due: {expense['due_date']}th"
            )

    else:

        st.info("You haven't added any recurring expenses yet.")

    st.divider()

    st.write("Your monthly income:")

    st.metric(
        "Income",
        f"₹{user['monthly_income']:,.2f}"
    )

    if st.button("Go to Home Page"):

        st.switch_page("app.py")
