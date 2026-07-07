import streamlit as st

from utils.data_loader import load_data

st.set_page_config(layout="wide")

df = load_data()

st.title("🔍 Candidate Search")

branch = st.selectbox(

    "Branch",

    ["All"] + sorted(df["branch"].unique().tolist())

)

tier = st.selectbox(

    "College Tier",

    ["All"] + sorted(df["college_tier"].unique().tolist())

)

placement = st.selectbox(

    "Placement",

    ["All"] + sorted(df["placement_status"].unique().tolist())

)

minimum_cgpa = st.slider(

    "Minimum CGPA",

    float(df.cgpa.min()),

    float(df.cgpa.max()),

    7.0

)

filtered = df.copy()

if branch != "All":

    filtered = filtered[

        filtered.branch == branch

    ]

if tier != "All":

    filtered = filtered[

        filtered.college_tier == tier

    ]

if placement != "All":

    filtered = filtered[

        filtered.placement_status == placement

    ]

filtered = filtered[

    filtered.cgpa >= minimum_cgpa

]

st.success(

    f"{len(filtered):,} candidates found."

)

st.dataframe(

    filtered,

    use_container_width=True,

    height=600

)

csv = filtered.to_csv(index=False)

st.download_button(

    "⬇ Download CSV",

    csv,

    "filtered_candidates.csv",

    "text/csv"

)

excel = filtered.to_excel