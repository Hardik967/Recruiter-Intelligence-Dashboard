import streamlit as st
from utils.data_loader import load_data

st.set_page_config(
    page_title="Recruiter Intelligence Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

df = load_data()

st.title("📊 Recruiter Intelligence Dashboard")
st.markdown(
    """
Welcome to the Recruiter Intelligence Dashboard.

Use the navigation menu on the left to explore:

- Executive Overview
- Recruitment Funnel
- Branch Analytics
- College Tier Analysis
- Skills Analysis
- Salary Insights
- Candidate Search
- Data Quality
- Report Export
"""
)

st.success(f"Dataset Loaded Successfully ✅ ({len(df):,} records)")