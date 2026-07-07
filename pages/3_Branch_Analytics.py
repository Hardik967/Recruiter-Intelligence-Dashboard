import streamlit as st
import pandas as pd

from utils.data_loader import load_data
from utils.filters import sidebar_filters
from utils.charts import *

st.set_page_config(layout="wide")

df = load_data()

df = sidebar_filters(df)

st.title("🏫 Branch Analytics")

# -----------------------------

placement = (

    df[df["placement_status"]=="Placed"]

    .groupby("branch")

    .size()

    .reset_index(name="Placed Students")

)

salary = (

    df[df["salary_package_lpa"]>0]

    .groupby("branch")["salary_package_lpa"]

    .mean()

    .reset_index()

)

coding = (

    df.groupby("branch")["coding_skill_score"]

    .mean()

    .reset_index()

)

cgpa = (

    df.groupby("branch")["cgpa"]

    .mean()

    .reset_index()

)

# -----------------------------

left,right=st.columns(2)

with left:

    st.plotly_chart(

        bar_chart(

            placement,

            "branch",

            "Placed Students",

            "Placements by Branch"

        ),

        use_container_width=True

    )

with right:

    st.plotly_chart(

        bar_chart(

            salary,

            "branch",

            "salary_package_lpa",

            "Average Salary"

        ),

        use_container_width=True

    )

st.divider()

left,right=st.columns(2)

with left:

    st.plotly_chart(

        bar_chart(

            coding,

            "branch",

            "coding_skill_score",

            "Average Coding Score"

        ),

        use_container_width=True

    )

with right:

    st.plotly_chart(

        bar_chart(

            cgpa,

            "branch",

            "cgpa",

            "Average CGPA"

        ),

        use_container_width=True

    )

st.divider()

st.subheader("Branch Summary")

summary = (

    df.groupby("branch")

    .agg(

        Students=("student_id","count"),

        Average_CGPA=("cgpa","mean"),

        Average_Coding=("coding_skill_score","mean"),

        Average_Salary=("salary_package_lpa","mean")

    )

)

st.dataframe(summary,use_container_width=True)