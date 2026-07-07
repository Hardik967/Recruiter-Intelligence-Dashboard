import streamlit as st
import plotly.express as px

from utils.data_loader import load_data
from utils.filters import sidebar_filters

st.set_page_config(layout="wide")

df = load_data()

df = sidebar_filters(df)

placed = df[df["salary_package_lpa"] > 0]

st.title("💰 Salary Insights")

c1,c2,c3,c4 = st.columns(4)

c1.metric(
    "Average",
    f"{placed['salary_package_lpa'].mean():.2f} LPA"
)

c2.metric(
    "Median",
    f"{placed['salary_package_lpa'].median():.2f} LPA"
)

c3.metric(
    "Maximum",
    f"{placed['salary_package_lpa'].max():.2f} LPA"
)

c4.metric(
    "Minimum",
    f"{placed['salary_package_lpa'].min():.2f} LPA"
)

st.divider()

left,right=st.columns(2)

with left:

    fig=px.histogram(
        placed,
        x="salary_package_lpa",
        nbins=35,
        title="Salary Distribution"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

with right:

    fig=px.box(
        placed,
        x="branch",
        y="salary_package_lpa",
        title="Branch-wise Salary"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

st.divider()

fig=px.bar(

    placed.groupby("branch")["salary_package_lpa"]

    .mean()

    .reset_index(),

    x="branch",

    y="salary_package_lpa",

    text_auto=True,

    title="Average Salary by Branch"

)

st.plotly_chart(
    fig,
    use_container_width=True
)

fig=px.scatter(

    placed,

    x="cgpa",

    y="salary_package_lpa",

    color="college_tier",

    title="CGPA vs Salary"

)

st.plotly_chart(
    fig,
    use_container_width=True
)