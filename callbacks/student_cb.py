"""
callbacks/student_cb.py — Reactive callbacks for the Student Performance tab.
4 charts: score box-plots, study scatter, absence bar, education heatmap.
"""
import plotly.express as px
import plotly.graph_objects as go
from dash import Input, Output, callback

from data_loader import get_student_df
from theme import (
    apply_theme, SEX_COLORS, GRADE_COLORS, CYAN, VIOLET,
    EMERALD, AMBER, PINK, TEXT_MUTED,
)

EDU_ORDER = [
    "some high school", "high school", "some college",
    "associate's degree", "bachelor's degree", "master's degree"
]


def _filter(gender, lunch, prep, edu):
    df = get_student_df().copy()
    if gender != "All":
        df = df[df["gender"] == gender]
    if lunch != "All":
        df = df[df["lunch"] == lunch]
    if prep != "All":
        df = df[df["test_preparation_course"] == prep]
    if edu != "All":
        df = df[df["parental_level_of_education"] == edu]
    return df


# ── 1. Score box-plots by subject × gender ───────────────────────────────────
@callback(
    Output("s-score-box", "figure"),
    Input("s-gender-filter", "value"),
    Input("s-lunch-filter",  "value"),
    Input("s-prep-filter",   "value"),
    Input("s-edu-filter",    "value"),
)
def update_score_box(gender, lunch, prep, edu):
    df = _filter(gender, lunch, prep, edu)
    if df.empty:
        return go.Figure()

    import pandas as pd
    melted = df.melt(
        id_vars=["gender"],
        value_vars=["math_score", "reading_score", "writing_score"],
        var_name="Subject", value_name="Score",
    )
    melted["Subject"] = melted["Subject"].map({
        "math_score": "Math",
        "reading_score": "Reading",
        "writing_score": "Writing",
    })
    melted["gender_label"] = melted["gender"].str.capitalize()

    fig = px.box(
        melted,
        x="Subject",
        y="Score",
        color="gender_label",
        color_discrete_map={"Female": PINK, "Male": CYAN},
        notched=True,
        points=False,
        labels={"gender_label": "Gender", "Score": "Score (0–100)"},
    )
    fig.update_traces(line_width=1.5)
    return apply_theme(fig)


# ── 2. Study hours vs avg score scatter + trendline ──────────────────────────
@callback(
    Output("s-study-scatter", "figure"),
    Input("s-gender-filter", "value"),
    Input("s-lunch-filter",  "value"),
    Input("s-prep-filter",   "value"),
    Input("s-edu-filter",    "value"),
)
def update_study_scatter(gender, lunch, prep, edu):
    import numpy as np

    df = _filter(gender, lunch, prep, edu)
    if df.empty:
        return go.Figure()

    fig = go.Figure()

    # ── One scatter trace per grade group ─────────────────────────────────────
    grade_order = ["F (<50)", "D (50-60)", "C (60-70)", "B (70-80)", "A (80-90)", "A+ (90+)"]
    for grade in grade_order:
        sub = df[df["grade"].astype(str) == grade]
        if sub.empty:
            continue
        fig.add_trace(go.Scatter(
            x=sub["weekly_study_hours"],
            y=sub["avg_score"],
            mode="markers",
            name=grade,
            marker=dict(color=GRADE_COLORS.get(grade, CYAN), size=5, opacity=0.75),
            hovertemplate=(
                "<b>%{customdata[0]}</b><br>"
                "Study Hours: %{x:.1f}<br>"
                "Avg Score: %{y:.1f}<br>"
                "Absences: %{customdata[1]}<br>"
                "Lunch: %{customdata[2]}<extra></extra>"
            ),
            customdata=sub[["gender", "absences", "lunch"]].values,
        ))

    # ── OLS trendline via numpy polyfit ───────────────────────────────────────
    x_vals = df["weekly_study_hours"].values
    y_vals = df["avg_score"].values
    if len(x_vals) >= 2:
        coeffs = np.polyfit(x_vals, y_vals, 1)
        x_line = np.linspace(x_vals.min(), x_vals.max(), 100)
        y_line = np.polyval(coeffs, x_line)
        fig.add_trace(go.Scatter(
            x=x_line,
            y=y_line,
            mode="lines",
            name=f"Trend (slope={coeffs[0]:+.2f}/hr)",
            line=dict(color=AMBER, width=2, dash="dash"),
            hoverinfo="skip",
        ))

    fig.update_layout(
        xaxis_title="Weekly Study Hours",
        yaxis_title="Avg Score",
    )
    return apply_theme(fig)


# ── 3. Absences group vs avg score bar ───────────────────────────────────────
@callback(
    Output("s-absence-bar", "figure"),
    Input("s-gender-filter", "value"),
    Input("s-lunch-filter",  "value"),
    Input("s-prep-filter",   "value"),
    Input("s-edu-filter",    "value"),
)
def update_absence_bar(gender, lunch, prep, edu):
    df = _filter(gender, lunch, prep, edu)
    if df.empty:
        return go.Figure()

    absence_order = ["None", "Low (1-5)", "Moderate (6-10)", "High (10+)"]
    grp = (
        df.groupby("absence_group", observed=True)["avg_score"]
        .agg(["mean", "count"])
        .reset_index()
    )
    grp.columns = ["Absences", "Avg Score", "Count"]
    grp["Absences"] = grp["Absences"].astype(str)
    grp = grp.set_index("Absences").reindex(absence_order).dropna().reset_index()
    grp["Avg Score"] = grp["Avg Score"].round(1)

    colors = [EMERALD, CYAN, AMBER, "#ef4444"]
    fig = go.Figure(go.Bar(
        x=grp["Absences"],
        y=grp["Avg Score"],
        marker_color=colors[:len(grp)],
        text=grp["Avg Score"].apply(lambda v: f"{v:.1f}"),
        textposition="outside",
        hovertemplate="<b>%{x}</b><br>Avg Score: %{y:.1f}<br>Students: %{customdata}<extra></extra>",
        customdata=grp["Count"],
    ))
    fig.add_hline(
        y=df["avg_score"].mean(), line_dash="dot",
        line_color=VIOLET,
        annotation_text=f"Overall Mean: {df['avg_score'].mean():.1f}",
        annotation_font_color=VIOLET,
    )
    fig.update_layout(
        xaxis_title="Absence Group",
        yaxis_title="Average Score",
        yaxis_range=[40, 90],
    )
    return apply_theme(fig)


# ── 4. Education × Lunch heatmap ──────────────────────────────────────────────
@callback(
    Output("s-edu-heatmap", "figure"),
    Input("s-gender-filter", "value"),
    Input("s-lunch-filter",  "value"),
    Input("s-prep-filter",   "value"),
    Input("s-edu-filter",    "value"),
)
def update_edu_heatmap(gender, lunch, prep, edu):
    df = _filter(gender, lunch, prep, edu)
    if df.empty:
        return go.Figure()

    pivot = (
        df.groupby(
            ["parental_level_of_education", "lunch"], observed=True
        )["avg_score"]
        .mean()
        .unstack("lunch")
        .round(1)
    )

    # Keep only education levels present
    pivot = pivot.reindex(
        [e for e in EDU_ORDER if e in pivot.index]
    )
    short_labels = {
        "some high school": "Some HS",
        "high school": "High School",
        "some college": "Some College",
        "associate's degree": "Associate's",
        "bachelor's degree": "Bachelor's",
        "master's degree": "Master's",
    }
    pivot.index = [short_labels.get(i, i) for i in pivot.index]

    fig = go.Figure(go.Heatmap(
        z=pivot.values,
        x=pivot.columns.tolist(),
        y=pivot.index.tolist(),
        colorscale=[
            [0.0,  "#1e1040"],
            [0.5,  VIOLET],
            [1.0,  CYAN],
        ],
        text=pivot.values,
        texttemplate="%{text:.1f}",
        textfont={"size": 13, "color": "white"},
        hovertemplate="<b>%{y}</b><br>Lunch: %{x}<br>Avg Score: %{z:.1f}<extra></extra>",
        colorbar=dict(title="Avg Score"),
    ))
    fig.update_layout(
        xaxis_title="Lunch Type",
        yaxis_title="Parental Education",
    )
    return apply_theme(fig)
