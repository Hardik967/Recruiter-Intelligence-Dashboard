import streamlit as st
import plotly.express as px

from utils.data_loader import load_data
from utils.filters import sidebar_filters

st.set_page_config(layout="wide")

df = load_data()
df = sidebar_filters(df)

st.title("🧠 Skills Analysis")

skills = [
    "coding_skill_score",
    "aptitude_score",
    "communication_skill_score",
    "logical_reasoning_score",
    "leadership_score",
    "extracurricular_score"
]

left, right = st.columns(2)

with left:

    feature = st.selectbox(
        "Select Skill",
        skills
    )

    fig = px.histogram(
        df,
        x=feature,
        nbins=25,
        title=f"{feature.replace('_',' ').title()} Distribution"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

with right:

    avg = (
        df[skills]
        .mean()
        .reset_index()
    )

    avg.columns = ["Skill","Average"]

    fig = px.bar(
        avg,
        x="Skill",
        y="Average",
        text_auto=True,
        title="Average Skill Scores"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

st.divider()

fig = px.scatter(
    df,
    x="coding_skill_score",
    y="salary_package_lpa",
    color="placement_status",
    title="Coding Score vs Salary"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

st.divider()

st.subheader("Average Skill Table")

st.dataframe(
    df[skills].describe().T,
    use_container_width=True
)