import streamlit as st
import plotly.graph_objects as go

from utils.data_loader import load_data
from utils.filters import sidebar_filters

st.set_page_config(layout="wide")

df = load_data()

df = sidebar_filters(df)

st.title("📈 Recruitment Funnel")

students = len(df)

eligible = len(
    df[
        (df["cgpa"] >= 7)
        &
        (df["backlogs"] == 0)
    ]
)

shortlisted = len(
    df[
        (df["coding_skill_score"] >= 70)
        &
        (df["communication_skill_score"] >= 60)
    ]
)

interview_ready = len(
    df[
        (df["mock_interview_score"] >= 60)
    ]
)

placed = len(
    df[
        df["placement_status"] == "Placed"
    ]
)

fig = go.Figure(
    go.Funnel(
        y=[
            "Students",
            "Eligible",
            "Shortlisted",
            "Interview Ready",
            "Placed"
        ],
        x=[
            students,
            eligible,
            shortlisted,
            interview_ready,
            placed
        ]
    )
)

st.plotly_chart(
    fig,
    use_container_width=True
)

st.divider()

c1, c2, c3 = st.columns(3)

c1.metric(
    "Eligible %",
    round(
        eligible/students*100,
        2
    ) if students else 0
)

c2.metric(
    "Interview %",
    round(
        interview_ready/students*100,
        2
    ) if students else 0
)

c3.metric(
    "Placement %",
    round(
        placed/students*100,
        2
    ) if students else 0
)

st.divider()

st.subheader("Funnel Stage Counts")

st.dataframe(
    {
        "Stage":[
            "Students",
            "Eligible",
            "Shortlisted",
            "Interview Ready",
            "Placed"
        ],
        "Count":[
            students,
            eligible,
            shortlisted,
            interview_ready,
            placed
        ]
    },
    use_container_width=True
)