"""
app.py — Entry point for the Interactive Data Visualization Dashboard.
Run:  python app.py   then open  http://127.0.0.1:8050
"""
import dash
import dash_bootstrap_components as dbc
from dash import dcc, html, Input, Output

# ── Import layouts ────────────────────────────────────────────────────────────
from layouts.overview import layout as overview_layout
from layouts.titanic  import layout as titanic_layout
from layouts.student  import layout as student_layout

# ── Import callbacks (side-effect: registers @callback decorators) ────────────
import callbacks.titanic_cb  # noqa: F401
import callbacks.student_cb  # noqa: F401

# ── Initialise app ────────────────────────────────────────────────────────────
app = dash.Dash(
    __name__,
    external_stylesheets=[dbc.themes.CYBORG],
    suppress_callback_exceptions=True,
    title="Interactive Data Visualization Dashboard",
    meta_tags=[
        {"name": "viewport", "content": "width=device-width, initial-scale=1"},
        {"name": "description",
         "content": (
             "Interactive multi-dataset dashboard revealing 4 critical patterns "
             "across Titanic survival and Student Performance data, enabling "
             "3 actionable decisions for educators and analysts."
         )},
    ],
)

# ── Expose Flask server for Gunicorn (required for Heroku/Render) ─────────────
server = app.server

# ── Shell layout (header + tabs) ──────────────────────────────────────────────
app.layout = html.Div([

    # ── Animated header ───────────────────────────────────────────────────────
    html.Header([
        html.Div([
            html.H1([
                "Interactive Data Visualization Dashboard",
                html.Span("v1.0", className="header-badge"),
            ], className="header-title"),
            html.P(
                "Titanic Survival × Student Performance  ·  "
                "4 Patterns Identified  ·  3 Decisions Enabled",
                className="header-sub",
            ),
        ]),
    ], className="dash-header"),

    # ── Tabs ──────────────────────────────────────────────────────────────────
    dbc.Tabs(
        id="main-tabs",
        active_tab="tab-overview",
        children=[
            dbc.Tab(label="📊 Overview",            tab_id="tab-overview"),
            dbc.Tab(label="🚢 Titanic Analysis",    tab_id="tab-titanic"),
            dbc.Tab(label="🎓 Student Performance", tab_id="tab-student"),
        ],
    ),

    # ── Tab content placeholder ───────────────────────────────────────────────
    html.Div(id="tab-content"),

], style={"minHeight": "100vh", "backgroundColor": "#0a0f1e"})


# ── Tab-switching callback ────────────────────────────────────────────────────
@app.callback(
    Output("tab-content", "children"),
    Input("main-tabs", "active_tab"),
)
def render_tab(active_tab):
    if active_tab == "tab-titanic":
        return titanic_layout()
    if active_tab == "tab-student":
        return student_layout()
    return overview_layout()   # default → Overview


# ── Run ───────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 8050))
    debug = os.environ.get("DASH_DEBUG", "true").lower() == "true"
    print("\n" + "="*60)
    print("  Interactive Data Visualization Dashboard")
    print(f"  Open ->  http://127.0.0.1:{port}")
    print("="*60 + "\n")
    app.run(debug=debug, host="0.0.0.0", port=port)
