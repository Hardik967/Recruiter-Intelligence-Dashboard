import streamlit as st

from utils.data_loader import load_data
from utils.validations import validate_dataset

st.set_page_config(layout="wide")

df = load_data()

st.title("✅ Data Quality Dashboard")

issues = validate_dataset(df)

if len(issues) == 0:

    st.success(
        "Dataset Passed All Validation Checks"
    )

else:

    st.error("Dataset Issues Found")

    for item in issues:

        st.write("•", item)

st.divider()

c1, c2, c3 = st.columns(3)

c1.metric(
    "Rows",
    len(df)
)

c2.metric(
    "Columns",
    len(df.columns)
)

c3.metric(
    "Duplicates",
    df.duplicated().sum()
)

st.divider()

st.subheader("Missing Values")

missing_df = df.isnull().sum().reset_index()
missing_df.columns = ["Column", "Missing Values"]

st.dataframe(
    missing_df,
    use_container_width=True
)