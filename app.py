
import streamlit as st

from database.db import init_db

# Page configuration
st.set_page_config(
    page_title="SpendWise",
    page_icon="💰",
    layout="wide"
)

from utils.styles import apply_styles

apply_styles()

# Initialize database
init_db()

# Initialize session state
if "user_id" not in st.session_state:
    st.session_state.user_id = None

# Main application
st.title("💰 SpendWise")

st.caption("Your personal finance companion.")

st.divider()

if st.session_state.user_id is None:

    st.subheader("Welcome to SpendWise!")

    st.write(
        "Manage your pocket money, salary "
        "and daily expenses in one place."
    )

    st.info("Please complete your profile to get started.")

    st.page_link(
        "pages/1_Profile.py",
        label="Create Your Profile",
        icon="👤"
    )

else:

    st.success("Your profile is ready!")

    st.write("Your User ID:", st.session_state.user_id)

    if st.button("Go to Dashboard"):
        st.switch_page("pages/2_Dashboard.py")

