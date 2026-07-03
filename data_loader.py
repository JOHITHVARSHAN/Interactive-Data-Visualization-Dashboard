"""
data_loader.py — Load and preprocess both datasets.
Cached with lru_cache so the CSVs are read only once per process.
"""
import os
from functools import lru_cache

import numpy as np
import pandas as pd

DATA_DIR = os.path.join(
    os.environ.get("PROJECT_ROOT", os.path.dirname(__file__)),
    "data"
)



@lru_cache(maxsize=1)
def get_titanic_df() -> pd.DataFrame:
    path = os.path.join(DATA_DIR, "titanic.csv")
    df = pd.read_csv(path)

    # ── Rename to lowercase ───────────────────────────────────────────────────
    df.columns = [c.lower() for c in df.columns]

    # ── Impute missing age with median ────────────────────────────────────────
    df["age"] = df["age"].fillna(df["age"].median())

    # ── Cap fare outliers at 99th percentile ──────────────────────────────────
    fare_cap = df["fare"].quantile(0.99)
    df["fare"] = df["fare"].clip(upper=fare_cap)

    # ── Derived columns ───────────────────────────────────────────────────────
    df["family_size"] = df["sibsp"] + df["parch"] + 1

    df["age_group"] = pd.cut(
        df["age"],
        bins=[0, 12, 17, 35, 60, 120],
        labels=["Child (<12)", "Teen (12-17)", "Young Adult (18-35)",
                "Adult (36-60)", "Senior (60+)"],
    )

    df["survived_label"] = df["survived"].map({1: "Survived", 0: "Did Not Survive"})
    df["pclass_label"] = df["pclass"].map({1: "1st Class", 2: "2nd Class", 3: "3rd Class"})
    df["sex_label"] = df["sex"].str.capitalize()

    return df


@lru_cache(maxsize=1)
def get_student_df() -> pd.DataFrame:
    path = os.path.join(DATA_DIR, "StudentsPerformance.csv")
    df = pd.read_csv(path)

    # ── Derived columns ───────────────────────────────────────────────────────
    df["avg_score"] = (
        df["math_score"] + df["reading_score"] + df["writing_score"]
    ) / 3

    df["grade"] = pd.cut(
        df["avg_score"],
        bins=[0, 50, 60, 70, 80, 90, 100],
        labels=["F (<50)", "D (50-60)", "C (60-70)", "B (70-80)",
                "A (80-90)", "A+ (90+)"],
    )

    df["study_group"] = pd.cut(
        df["weekly_study_hours"],
        bins=[0, 3, 6, 10, 25],
        labels=["Low (0-3h)", "Moderate (3-6h)", "High (6-10h)", "Very High (10h+)"],
    )

    df["absence_group"] = pd.cut(
        df["absences"],
        bins=[-1, 0, 5, 10, 30],
        labels=["None", "Low (1-5)", "Moderate (6-10)", "High (10+)"],
    )

    # Clean up education ordering for display
    edu_order = [
        "some high school", "high school", "some college",
        "associate's degree", "bachelor's degree", "master's degree"
    ]
    df["parental_level_of_education"] = pd.Categorical(
        df["parental_level_of_education"], categories=edu_order, ordered=True
    )

    return df


# ── Quick sanity check when run directly ─────────────────────────────────────
if __name__ == "__main__":
    t = get_titanic_df()
    s = get_student_df()
    print(f"Titanic : {t.shape}  — columns: {list(t.columns)}")
    print(f"Students: {s.shape}  — columns: {list(s.columns)}")
    print("\nTitanic survival rate:", f"{t['survived'].mean()*100:.1f}%")
    print("Student avg score   :", f"{s['avg_score'].mean():.1f}")
