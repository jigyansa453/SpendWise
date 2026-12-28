
import streamlit as st


def apply_styles():

    st.markdown("""
    <style>

    /* =================================
       MAIN APPLICATION
    ================================= */

    .stApp {
        background-color: #101A24;
        color: #E7EEF5;
    }

    .main .block-container {
        max-width: 1500px;
        padding: 2rem 3rem 3rem 3rem;
    }

    /* =================================
       HEADINGS
    ================================= */

    h1, h2, h3, h4 {
        color: #E7EEF5 !important;
        font-weight: 700 !important;
    }

    /* General text */
    .stApp p {
        color: #C3D0DC;
    }

    /* =================================
       SIDEBAR
    ================================= */

    section[data-testid="stSidebar"] {
        background-color: #192734;
        border-right: 1px solid #2B3D4C;
    }

    section[data-testid="stSidebar"] p,
    section[data-testid="stSidebar"] label {
        color: #DCE7EF !important;
    }

    /* =================================
       FORMS
    ================================= */

    div[data-testid="stForm"] {
        background-color: #192734 !important;
        padding: 25px;
        border-radius: 16px;
        border: 1px solid #2B3D4C;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.12);
    }

    /* =================================
       INPUT FIELDS
    ================================= */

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

    .stNumberInput button {
        background-color: #2B4050 !important;
        color: #FFFFFF !important;
        border-color: #405466 !important;
    }

    /* =================================
       DROPDOWN
    ================================= */

    .stSelectbox div[data-baseweb="select"] {
        background-color: #223342 !important;
        border-color: #405466 !important;
    }

    .stSelectbox div[data-baseweb="select"] * {
        color: #FFFFFF !important;
    }

    div[data-baseweb="popover"],
    div[data-baseweb="menu"] {
        background-color: #223342 !important;
    }

    div[data-baseweb="popover"] li {
        color: #FFFFFF !important;
    }

    /* =================================
       BUTTONS
    ================================= */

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
        color: #FFFFFF !important;
    }

    /* =================================
       DASHBOARD METRIC CARDS
    ================================= */

    div[data-testid="stMetric"] {
        background-color: #192734 !important;
        border: 1px solid #2B3D4C !important;
        border-radius: 16px;
        padding: 24px !important;
        min-height: 120px;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.12);
    }

    div[data-testid="stMetricLabel"] {
        color: #B8C8D6 !important;
        font-size: 16px !important;
    }

    div[data-testid="stMetricValue"] {
        color: #55C5A0 !important;
        font-size: 30px !important;
    }

    /* =================================
       PROGRESS BAR
    ================================= */

    div[data-testid="stProgress"] {
        background-color: #223342 !important;
        border-radius: 20px;
    }

    div[data-testid="stProgress"] > div {
        background-color: #223342 !important;
    }

    div[data-testid="stProgress"] div[role="progressbar"] {
        background-color: #176B5B !important;
    }

    /* =================================
       SUCCESS AND INFO MESSAGES
    ================================= */

    div[data-testid="stAlert"] {
        background-color: #192E35 !important;
        border: 1px solid #286D59 !important;
        border-radius: 12px;
    }

    div[data-testid="stAlert"] p {
        color: #A7E4CC !important;
    }

    /* =================================
       RADIO BUTTONS
    ================================= */

    .stRadio label {
        color: #E7EEF5 !important;
    }

    /* =================================
       DIVIDERS
    ================================= */

    hr {
        border-color: #2B3D4C !important;
    }

    /* =================================
       DATA TABLES
    ================================= */

    div[data-testid="stDataFrame"] {
        border: 1px solid #2B3D4C;
        border-radius: 12px;
        overflow: hidden;
    }

    /* =================================
       LINKS
    ================================= */

    a {
        color: #65A9E5 !important;
    }

    </style>
    """, unsafe_allow_html=True)
