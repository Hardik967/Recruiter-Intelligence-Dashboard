import streamlit as st


def sidebar_filters(df):

    st.sidebar.header("Dashboard Filters")

    branch = st.sidebar.multiselect(
        "Branch",
        sorted(df["branch"].unique()),
        default=sorted(df["branch"].unique())
    )

    tier = st.sidebar.multiselect(
        "College Tier",
        sorted(df["college_tier"].unique()),
        default=sorted(df["college_tier"].unique())
    )

    gender = st.sidebar.multiselect(
        "Gender",
        sorted(df["gender"].unique()),
        default=sorted(df["gender"].unique())
    )

    placement = st.sidebar.multiselect(
        "Placement Status",
        sorted(df["placement_status"].unique()),
        default=sorted(df["placement_status"].unique())
    )

    salary = st.sidebar.slider(
        "Salary (LPA)",
        0.0,
        float(df["salary_package_lpa"].max()),
        (
            0.0,
            float(df["salary_package_lpa"].max())
        )
    )

    filtered = df[
        (df["branch"].isin(branch))
        &
        (df["college_tier"].isin(tier))
        &
        (df["gender"].isin(gender))
        &
        (df["placement_status"].isin(placement))
        &
        (
            df["salary_package_lpa"].between(
                salary[0],
                salary[1]
            )
        )
    ]

    return filtered