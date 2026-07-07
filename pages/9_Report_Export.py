import streamlit as st

from utils.data_loader import load_data
from utils.exports import convert_excel

st.set_page_config(layout="wide")

df = load_data()

st.title("📄 Report Export")

st.write(
    "Download the complete recruiter analytics dataset."
)

csv = df.to_csv(index=False)

st.download_button(

    "Download CSV",

    csv,

    "Recruiter_Report.csv",

    "text/csv"

)

excel = convert_excel(df)

st.download_button(

    "Download Excel",

    excel,

    "Recruiter_Report.xlsx",

    "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"

)

st.divider()

st.dataframe(

    df.head(50),

    use_container_width=True

)