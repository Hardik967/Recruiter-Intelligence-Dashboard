import streamlit as st
import plotly.express as px

from utils.data_loader import load_data
from utils.filters import sidebar_filters
from utils.metrics import *

st.set_page_config(layout="wide")

df = load_data()

df = sidebar_filters(df)

st.title("📊 Executive Overview")

c1, c2, c3 = st.columns(3)

c4, c5, c6 = st.columns(3)

c1.metric(
    "Students",
    f"{total_students(df):,}"
)

c2.metric(
    "Eligible",
    eligible_students(df)
)

c3.metric(
    "Placed",
    placed_students(df)
)

c4.metric(
    "Placement %",
    f"{placement_rate(df)}%"
)

c5.metric(
    "Average Salary",
    f"{average_salary(df)} LPA"
)

c6.metric(
    "Highest Salary",
    f"{highest_salary(df)} LPA"
)

st.divider()

left, right = st.columns(2)

with left:

    fig = px.pie(
        df,
        names="placement_status",
        title="Placement Status"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

with right:

    fig = px.histogram(
        df,
        x="salary_package_lpa",
        title="Salary Distribution"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

fig = px.bar(
    df.groupby("branch").size().reset_index(name="Students"),
    x="branch",
    y="Students",
    title="Students by Branch"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

fig = px.box(
    df,
    x="branch",
    y="salary_package_lpa",
    title="Salary by Branch"
)

st.plotly_chart(
    fig,
    use_container_width=True
)