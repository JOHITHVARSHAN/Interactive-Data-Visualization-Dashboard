"""
callbacks/titanic_cb.py — Reactive callbacks for the Titanic Analysis tab.
4 charts: survival bar, age histogram, fare scatter, correlation heatmap.
"""
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from dash import Input, Output, callback

from data_loader import get_titanic_df
from theme import (
    apply_theme, SURVIVAL_COLORS, CLASS_COLORS, CYAN, VIOLET,
    AMBER, TEXT_MUTED, BG_DARK,
)


def _filter(pclass, sex, age_group):
    df = get_titanic_df().copy()
    if pclass != "All":
        df = df[df["pclass_label"] == pclass]
    if sex != "All":
        df = df[df["sex_label"] == sex]
    if age_group != "All":
        df = df[df["age_group"] == age_group]
    return df


# ── 1. Survival bar by class × sex ───────────────────────────────────────────
@callback(
    Output("t-survival-bar", "figure"),
    Input("t-class-filter", "value"),
    Input("t-sex-filter",   "value"),
    Input("t-age-filter",   "value"),
)
def update_survival_bar(pclass, sex, age_group):
    df = _filter(pclass, sex, age_group)
    if df.empty:
        return go.Figure()

    grp = (
        df.groupby(["pclass_label", "sex_label", "survived_label"])
        .size()
        .reset_index(name="count")
    )
    total = grp.groupby(["pclass_label", "sex_label"])["count"].transform("sum")
    grp["pct"] = (grp["count"] / total * 100).round(1)

    fig = px.bar(
        grp,
        x="pclass_label",
        y="pct",
        color="survived_label",
        barmode="group",
        facet_col="sex_label",
        color_discrete_map=SURVIVAL_COLORS,
        text=grp["pct"].apply(lambda v: f"{v:.0f}%"),
        labels={"pclass_label": "Class", "pct": "% Passengers", "survived_label": ""},
        title="",
    )
    fig.update_traces(textposition="outside", textfont_size=11)
    fig.update_layout(
        legend=dict(orientation="h", y=-0.15),
        uniformtext_minsize=9,
    )
    fig.for_each_annotation(lambda a: a.update(text=a.text.replace("sex_label=", "")))
    return apply_theme(fig)


# ── 2. Age histogram (survived vs not) ───────────────────────────────────────
@callback(
    Output("t-age-hist", "figure"),
    Input("t-class-filter", "value"),
    Input("t-sex-filter",   "value"),
    Input("t-age-filter",   "value"),
)
def update_age_hist(pclass, sex, age_group):
    df = _filter(pclass, sex, age_group)
    if df.empty:
        return go.Figure()

    fig = px.histogram(
        df,
        x="age",
        color="survived_label",
        barmode="overlay",
        nbins=30,
        opacity=0.75,
        color_discrete_map=SURVIVAL_COLORS,
        labels={"age": "Age", "count": "Passengers", "survived_label": ""},
    )
    fig.add_vline(x=12, line_dash="dot", line_color=AMBER,
                  annotation_text="Children (<12)", annotation_font_color=AMBER)
    fig.update_layout(legend=dict(orientation="h", y=-0.18))
    return apply_theme(fig)


# ── 3. Fare vs Age scatter ────────────────────────────────────────────────────
@callback(
    Output("t-fare-scatter", "figure"),
    Input("t-class-filter", "value"),
    Input("t-sex-filter",   "value"),
    Input("t-age-filter",   "value"),
)
def update_fare_scatter(pclass, sex, age_group):
    df = _filter(pclass, sex, age_group)
    if df.empty:
        return go.Figure()

    fig = px.scatter(
        df,
        x="age",
        y="fare",
        color="survived_label",
        symbol="pclass_label",
        color_discrete_map=SURVIVAL_COLORS,
        opacity=0.65,
        size_max=8,
        labels={
            "age": "Age", "fare": "Fare (£)",
            "survived_label": "", "pclass_label": "Class",
        },
        hover_data=["sex_label", "pclass_label"],
    )
    fig.update_traces(marker=dict(size=6))
    return apply_theme(fig)


# ── 4. Numeric correlation heatmap ───────────────────────────────────────────
@callback(
    Output("t-heatmap", "figure"),
    Input("t-class-filter", "value"),
    Input("t-sex-filter",   "value"),
    Input("t-age-filter",   "value"),
)
def update_heatmap(pclass, sex, age_group):
    df = _filter(pclass, sex, age_group)
    if df.empty:
        return go.Figure()

    num_cols = ["survived", "pclass", "age", "sibsp", "parch", "fare", "family_size"]
    corr = df[num_cols].corr().round(2)

    readable = {
        "survived": "Survived", "pclass": "Class", "age": "Age",
        "sibsp": "Siblings/Sp", "parch": "Parents/Ch",
        "fare": "Fare", "family_size": "Family Size",
    }
    corr.index   = [readable[c] for c in corr.index]
    corr.columns = [readable[c] for c in corr.columns]

    fig = go.Figure(go.Heatmap(
        z=corr.values,
        x=corr.columns.tolist(),
        y=corr.index.tolist(),
        colorscale=[
            [0.0,  "#ef4444"],
            [0.5,  "#0e1628"],
            [1.0,  CYAN],
        ],
        zmid=0,
        text=corr.values,
        texttemplate="%{text:.2f}",
        textfont={"size": 11},
        hovertemplate="%{y} × %{x}: %{z:.2f}<extra></extra>",
    ))
    fig.update_layout(
        xaxis=dict(side="bottom", tickangle=-30),
        coloraxis_showscale=True,
    )
    return apply_theme(fig)
