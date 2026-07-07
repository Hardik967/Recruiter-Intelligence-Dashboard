import streamlit as st

from utils.data_loader import load_data
from utils.filters import sidebar_filters
from utils.charts import *

st.set_page_config(layout="wide")

df=load_data()

df=sidebar_filters(df)

st.title("🏢 College Tier Analysis")

placement=(

    df[df["placement_status"]=="Placed"]

    .groupby("college_tier")

    .size()

    .reset_index(name="Placed")

)

salary=(

    df.groupby("college_tier")["salary_package_lpa"]

    .mean()

    .reset_index()

)

coding=(

    df.groupby("college_tier")["coding_skill_score"]

    .mean()

    .reset_index()

)

communication=(

    df.groupby("college_tier")["communication_skill_score"]

    .mean()

    .reset_index()

)

left,right=st.columns(2)

with left:

    st.plotly_chart(

        pie_chart(

            placement,

            "college_tier",

            "Placed",

            "Placement Distribution"

        ),

        use_container_width=True

    )

with right:

    st.plotly_chart(

        bar_chart(

            salary,

            "college_tier",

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

            "college_tier",

            "coding_skill_score",

            "Coding Score"

        ),

        use_container_width=True

    )

with right:

    st.plotly_chart(

        bar_chart(

            communication,

            "college_tier",

            "communication_skill_score",

            "Communication Score"

        ),

        use_container_width=True

    )

st.divider()

tier_summary=(

    df.groupby("college_tier")

    .agg(

        Students=("student_id","count"),

        Average_CGPA=("cgpa","mean"),

        Average_Salary=("salary_package_lpa","mean"),

        Average_Coding=("coding_skill_score","mean")

    )

)

st.dataframe(

    tier_summary,

    use_container_width=True

)