
import streamlit as st

def apply_styles():

    st.markdown("""
    <style>

    /* MAIN BACKGROUND */
    .stApp {
        background-color: #101A24;
        color: #E7EEF5;
    }

    .main .block-container {
        padding-top: 2rem;
        padding-bottom: 3rem;
        max-width: 1200px;
    }

    /* HEADINGS */
    h1, h2, h3, h4 {
        color: #E7EEF5 !important;
        font-weight: 700 !important;
    }

    /* GENERAL TEXT */
    .stApp p,
    .stApp label,
    .stApp .stMarkdown {
        color: #C3D0DC;
    }

    /* SIDEBAR */
    section[data-testid="stSidebar"] {
        background-color: #192734;
        border-right: 1px solid #2B3D4C;
    }

    section[data-testid="stSidebar"] * {
        color: #DCE7EF;
    }

    /* CARDS AND FORMS */
    div[data-testid="stForm"] {
        background-color: #192734;
        padding: 25px;
        border-radius: 16px;
        border: 1px solid #2B3D4C;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.12);
    }

    div[data-testid="stMetric"] {
        background-color: #192734;
        border: 1px solid #2B3D4C;
        padding: 18px;
        border-radius: 14px;
    }

    div[data-testid="stMetricLabel"] {
        color: #AFC0CE !important;
    }

    div[data-testid="stMetricValue"] {
        color: #55C5A0 !important;
    }

    /* TEXT INPUTS */
    .stTextInput input,
    .stNumberInput input,
    .stDateInput input {
        background-color: #223342 !important;
        color: #FFFFFF !important;
        border: 1px solid #405466 !important;
        border-radius: 9px;
    }

    .stTextInput input::placeholder {
        color: #AFC0CE !important;
        opacity: 1 !important;
    }

    /* NUMBER INPUT BUTTONS */
    .stNumberInput button {
        background-color: #2B4050 !important;
        color: #FFFFFF !important;
        border-color: #405466 !important;
    }

    /* SELECT BOX */
    .stSelectbox div[data-baseweb="select"] {
        background-color: #223342 !important;
        border-color: #405466 !important;
    }

    .stSelectbox div[data-baseweb="select"] * {
        color: #FFFFFF !important;
    }

    /* DROPDOWN MENU */
    div[data-baseweb="popover"],
    div[data-baseweb="menu"] {
        background-color: #223342 !important;
    }

    div[data-baseweb="popover"] li {
        color: #FFFFFF !important;
    }

    /* BUTTONS */
    div.stButton > button,
    div[data-testid="stFormSubmitButton"] > button {
        background-color: #176B5B !important;
        color: #FFFFFF !important;
        border: 1px solid #23866F !important;
        border-radius: 9px;
        padding: 10px 20px;
        font-weight: 600;
    }

    div.stButton > button:hover,
    div[data-testid="stFormSubmitButton"] > button:hover {
        background-color: #21856E !important;
        border-color: #21856E !important;
    }

    /* SUCCESS MESSAGE */
    div[data-testid="stAlert"] {
        background-color: #183D35 !important;
        border: 1px solid #286D59 !important;
        border-radius: 12px;
    }

    div[data-testid="stAlert"] p,
    div[data-testid="stAlert"] span {
        color: #A7E4CC !important;
    }

    /* RADIO BUTTONS */
    .stRadio label {
        color: #E7EEF5 !important;
    }

    /* DIVIDERS */
    hr {
        border-color: #2B3D4C !important;
    }

    /* LINKS */
    a {
        color: #65A9E5 !important;
    }

    </style>
    """, unsafe_allow_html=True)
