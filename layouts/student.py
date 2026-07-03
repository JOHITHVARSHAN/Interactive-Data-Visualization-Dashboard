"""
layouts/student.py — Student Performance tab UI (filter controls + chart shells).
Figures are filled in by callbacks/student_cb.py.
"""
from dash import html, dcc
import dash_bootstrap_components as dbc
from data_loader import get_student_df

_s = get_student_df()

GENDER_OPTIONS = [{"label": "All Genders", "value": "All"}] + [
    {"label": g.capitalize(), "value": g} for g in sorted(_s["gender"].unique())
]
LUNCH_OPTIONS  = [{"label": "All Lunch Types", "value": "All"}] + [
    {"label": l.title(), "value": l} for l in sorted(_s["lunch"].unique())
]
PREP_OPTIONS   = [{"label": "All", "value": "All"},
                  {"label": "Test Prep Completed", "value": "completed"},
                  {"label": "No Test Prep", "value": "none"}]
EDU_OPTIONS    = [{"label": "All Education Levels", "value": "All"}] + [
    {"label": e.title(), "value": e}
    for e in _s["parental_level_of_education"].cat.categories.tolist()
]


def _dd(id_, options, label, value="All"):
    return html.Div([
        html.Div(label, className="filter-label"),
        dcc.Dropdown(id=id_, options=options, value=value,
                     clearable=False, style={"minWidth": "195px"}),
    ])


def layout():
    return html.Div([

        # ── Filter row ───────────────────────────────────────────────────────
        html.Div([
            html.Span("🔍 Filters", style={"fontWeight":"600","color":"var(--cyan)","marginRight":"8px"}),
            _dd("s-gender-filter", GENDER_OPTIONS, "Gender"),
            _dd("s-lunch-filter",  LUNCH_OPTIONS,  "Lunch Type"),
            _dd("s-prep-filter",   PREP_OPTIONS,   "Test Prep"),
            _dd("s-edu-filter",    EDU_OPTIONS,    "Parental Education"),
        ], className="filter-row"),

        # ── Row 1: Subject score box-plots  |  Study hours scatter ───────────
        dbc.Row([
            dbc.Col([
                html.Div([
                    html.Div([
                        html.Span(className="dot"),
                        "Score Distributions by Subject  ",
                        html.Span("Pattern #3", style={"fontSize":"11px","color":"var(--pink)","background":"rgba(236,72,153,0.1)","padding":"2px 8px","borderRadius":"10px"}),
                    ], className="section-title"),
                    dcc.Graph(id="s-score-box", config={"displayModeBar": False}),
                ], className="glass-card"),
            ], md=7),
            dbc.Col([
                html.Div([
                    html.Div([
                        html.Span(className="dot"),
                        "Study Hours vs Avg Score  ",
                        html.Span("Pattern #4", style={"fontSize":"11px","color":"var(--cyan)","background":"rgba(0,212,255,0.1)","padding":"2px 8px","borderRadius":"10px"}),
                    ], className="section-title"),
                    dcc.Graph(id="s-study-scatter", config={"displayModeBar": False}),
                ], className="glass-card"),
            ], md=5),
        ], className="g-3 mb-24"),

        # ── Row 2: Absence impact bar  |  Parental education heatmap ─────────
        dbc.Row([
            dbc.Col([
                html.Div([
                    html.Div([
                        html.Span(className="dot"),
                        "Absences vs Average Score  ",
                        html.Span("Pattern #1", style={"fontSize":"11px","color":"var(--emerald)","background":"rgba(16,185,129,0.1)","padding":"2px 8px","borderRadius":"10px"}),
                    ], className="section-title"),
                    dcc.Graph(id="s-absence-bar", config={"displayModeBar": False}),
                ], className="glass-card"),
            ], md=5),
            dbc.Col([
                html.Div([
                    html.Div([
                        html.Span(className="dot"),
                        "Avg Score by Education × Lunch  ",
                        html.Span("Pattern #2", style={"fontSize":"11px","color":"var(--amber)","background":"rgba(245,158,11,0.1)","padding":"2px 8px","borderRadius":"10px"}),
                    ], className="section-title"),
                    dcc.Graph(id="s-edu-heatmap", config={"displayModeBar": False}),
                ], className="glass-card"),
            ], md=7),
        ], className="g-3"),

    ], className="page-content")
