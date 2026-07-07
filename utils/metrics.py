import pandas as pd


def total_students(df):
    return len(df)


def placed_students(df):
    return len(df[df["placement_status"] == "Placed"])


def unplaced_students(df):
    return len(df[df["placement_status"] != "Placed"])


def placement_rate(df):
    if len(df) == 0:
        return 0

    return round(
        placed_students(df) / len(df) * 100,
        2
    )


def average_salary(df):
    placed = df[df["salary_package_lpa"] > 0]

    if len(placed) == 0:
        return 0

    return round(
        placed["salary_package_lpa"].mean(),
        2
    )


def highest_salary(df):

    if len(df) == 0:
        return 0

    return round(
        df["salary_package_lpa"].max(),
        2
    )


def median_salary(df):

    placed = df[df["salary_package_lpa"] > 0]

    if len(placed) == 0:
        return 0

    return round(
        placed["salary_package_lpa"].median(),
        2
    )


def eligible_students(df):

    eligible = df[
        (df["cgpa"] >= 7)
        &
        (df["backlogs"] == 0)
    ]

    return len(eligible)