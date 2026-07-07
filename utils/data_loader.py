import pandas as pd
import streamlit as st
from pathlib import Path

DATA_PATH = Path("data/student_placement_prediction_dataset_2026.csv")


@st.cache_data
def load_data():
    try:
        df = pd.read_csv(DATA_PATH)

        # Remove duplicate rows
        df = df.drop_duplicates()

        # Fill missing numeric values
        numeric_cols = df.select_dtypes(include="number").columns
        df[numeric_cols] = df[numeric_cols].fillna(0)

        # Fill missing categorical values
        categorical_cols = df.select_dtypes(include="object").columns
        df[categorical_cols] = df[categorical_cols].fillna("Unknown")

        return df

    except FileNotFoundError:
        st.error("Dataset not found.")
        st.stop()

    except Exception as e:
        st.error(f"Error loading dataset:\n{e}")
        st.stop()