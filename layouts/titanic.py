"""
layouts/titanic.py — Titanic Analysis tab UI (static shell + filter controls).
All chart figures are filled in by callbacks/titanic_cb.py.
"""
from dash import html, dcc
import dash_bootstrap_components as dbc
from data_loader import get_titanic_df

# Pre-compute filter options once
_t = get_titanic_df()
CLASS_OPTIONS  = [{"label": "All Classes", "value": "All"}] + [
    {"label": v, "value": v} for v in sorted(_t["pclass_label"].unique())
]
SEX_OPTIONS    = [{"label": "All Genders", "value": "All"}] + [
    {"label": v, "value": v} for v in sorted(_t["sex_label"].unique())
]
AGE_OPTIONS    = [{"label": "All Age Groups", "value": "All"}] + [
    {"label": v, "value": v} for v in _t["age_group"].cat.categories.tolist()
]


def _filter_dropdown(id_, options, label, value="All"):
    return html.Div([
        html.Div(label, className="filter-label"),
        dcc.Dropdown(
            id=id_,
            options=options,
            value=value,
            clearable=False,
            style={"minWidth": "170px"},
        ),
    ])


def layout():
    return html.Div([

        # ── Filter row ───────────────────────────────────────────────────────
        html.Div([
            html.Span("🔍 Filters", style={"fontWeight":"600","color":"var(--cyan)","marginRight":"8px"}),
            _filter_dropdown("t-class-filter",  CLASS_OPTIONS, "Passenger Class"),
            _filter_dropdown("t-sex-filter",    SEX_OPTIONS,   "Gender"),
            _filter_dropdown("t-age-filter",    AGE_OPTIONS,   "Age Group"),
        ], className="filter-row"),

        # ── Row 1: Survival by Class×Sex  |  Age Distribution ───────────────
        dbc.Row([
            dbc.Col([
                html.Div([
                    html.Div([
                        html.Span(className="dot"),
                        "Survival Rate by Class & Gender  ",
                        html.Span("Pattern #3", style={"fontSize":"11px","color":"var(--cyan)","background":"rgba(0,212,255,0.1)","padding":"2px 8px","borderRadius":"10px"}),
                    ], className="section-title"),
                    dcc.Graph(id="t-survival-bar", config={"displayModeBar": False}),
                ], className="glass-card"),
            ], md=6),
            dbc.Col([
                html.Div([
                    html.Div([
                        html.Span(className="dot"),
                        "Age Distribution — Survived vs Not  ",
                        html.Span("Pattern #4", style={"fontSize":"11px","color":"var(--violet)","background":"rgba(124,58,237,0.1)","padding":"2px 8px","borderRadius":"10px"}),
                    ], className="section-title"),
                    dcc.Graph(id="t-age-hist", config={"displayModeBar": False}),
                ], className="glass-card"),
            ], md=6),
        ], className="g-3 mb-24"),

        # ── Row 2: Fare vs Age scatter  |  Correlation heatmap ───────────────
        dbc.Row([
            dbc.Col([
                html.Div([
                    html.Div([
                        html.Span(className="dot"),
                        "Fare vs Age (Coloured by Survival)",
                    ], className="section-title"),
                    dcc.Graph(id="t-fare-scatter", config={"displayModeBar": False}),
                ], className="glass-card"),
            ], md=6),
            dbc.Col([
                html.Div([
                    html.Div([
                        html.Span(className="dot"),
                        "Feature Correlation Heatmap  ",
                        html.Span("Pattern #2", style={"fontSize":"11px","color":"var(--amber)","background":"rgba(245,158,11,0.1)","padding":"2px 8px","borderRadius":"10px"}),
                    ], className="section-title"),
                    dcc.Graph(id="t-heatmap", config={"displayModeBar": False}),
                ], className="glass-card"),
            ], md=6),
        ], className="g-3"),

    ], className="page-content")
