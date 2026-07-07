import pandas as pd


REQUIRED_COLUMNS = [
    "student_id",
    "branch",
    "cgpa",
    "placement_status",
    "salary_package_lpa",
    "college_tier",
    "coding_skill_score"
]


def validate_dataset(df):

    issues = []

    missing = []

    for col in REQUIRED_COLUMNS:

        if col not in df.columns:
            missing.append(col)

    if missing:
        issues.append(
            f"Missing Columns : {', '.join(missing)}"
        )

    duplicates = df.duplicated().sum()

    if duplicates > 0:
        issues.append(
            f"Duplicate Records : {duplicates}"
        )

    nulls = df.isnull().sum().sum()

    if nulls > 0:
        issues.append(
            f"Missing Values : {nulls}"
        )

    invalid_salary = (df["salary_package_lpa"] < 0).sum()

    if invalid_salary > 0:
        issues.append(
            f"Negative Salary : {invalid_salary}"
        )

    invalid_cgpa = (
        (df["cgpa"] < 0)
        |
        (df["cgpa"] > 10)
    ).sum()

    if invalid_cgpa > 0:

        issues.append(
            f"Invalid CGPA : {invalid_cgpa}"
        )

    return issues