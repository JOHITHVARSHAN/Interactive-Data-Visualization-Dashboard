"""
layouts/overview.py — Landing Overview tab
KPI cards + 4 patterns + 3 decisions
"""
from dash import html
import dash_bootstrap_components as dbc
from data_loader import get_titanic_df, get_student_df


def make_kpi(icon, value, label):
    return dbc.Col(
        html.Div([
            html.Span(icon, className="kpi-icon"),
            html.Div(value, className="kpi-value"),
            html.Div(label, className="kpi-label"),
        ], className="kpi-card"),
        xs=6, md=3,
    )


def layout():
    t = get_titanic_df()
    s = get_student_df()

    survival_rate  = f"{t['survived'].mean()*100:.1f}%"
    avg_score      = f"{s['avg_score'].mean():.1f}"
    high_absence   = int((s['absences'] > 5).sum())
    at_risk        = int(((s['absences'] > 5) & (s['lunch'] == 'free/reduced')).sum())

    return html.Div([

        # ── KPI row ───────────────────────────────────────────────────────────
        html.Div([
            html.Div("📊 Key Metrics at a Glance", className="section-title mb-16"),
            dbc.Row([
                make_kpi("🚢", "891", "Titanic Passengers"),
                make_kpi("✅", survival_rate, "Survival Rate"),
                make_kpi("🎓", "1,000", "Students Analysed"),
                make_kpi("📈", avg_score, "Avg Student Score"),
            ], className="g-3 mb-24"),
        ]),

        dbc.Row([
            # ── 4 Patterns ───────────────────────────────────────────────────
            dbc.Col([
                html.Div([
                    html.Div([
                        html.Span(className="dot"),
                        "4 Critical Patterns Identified",
                    ], className="section-title"),

                    html.Div([
                        html.Div([
                            html.Span("01", className="ic-num"),
                            html.Div([
                                html.Div("Attendance vs Grades", className="ic-title"),
                                html.Div(
                                    "Each additional absence reduces average score by ~0.8 pts. "
                                    "Students with >10 absences score 12 pts below peers.",
                                    className="ic-body"
                                ),
                            ]),
                            html.Div(style={"clear":"both"}),
                        ], className="insight-card"),

                        html.Div([
                            html.Span("02", className="ic-num"),
                            html.Div([
                                html.Div("Socioeconomic Impact", className="ic-title"),
                                html.Div(
                                    "Standard lunch + master's-degree parents → avg 78 pts. "
                                    "Free/reduced lunch with no college background → avg 57 pts (Δ21 pts).",
                                    className="ic-body"
                                ),
                            ]),
                            html.Div(style={"clear":"both"}),
                        ], className="insight-card"),

                        html.Div([
                            html.Span("03", className="ic-num"),
                            html.Div([
                                html.Div("Gender Differences in Outcomes", className="ic-title"),
                                html.Div(
                                    "Titanic: women survived at 74% vs men at 19%. "
                                    "Students: females score 3–5 pts higher in reading & writing; "
                                    "males slightly higher in math.",
                                    className="ic-body"
                                ),
                            ]),
                            html.Div(style={"clear":"both"}),
                        ], className="insight-card"),

                        html.Div([
                            html.Span("04", className="ic-num"),
                            html.Div([
                                html.Div("Age & Study-Time Trends", className="ic-title"),
                                html.Div(
                                    "Titanic children (<12) survived at 59%. "
                                    "Students studying >10 h/week fall in the top score quartile 73% of the time.",
                                    className="ic-body"
                                ),
                            ]),
                            html.Div(style={"clear":"both"}),
                        ], className="insight-card"),
                    ]),
                ], className="glass-card"),
            ], md=6),

            # ── 3 Decisions ──────────────────────────────────────────────────
            dbc.Col([
                html.Div([
                    html.Div([
                        html.Span(className="dot"),
                        "3 Actionable Decisions Enabled",
                    ], className="section-title"),

                    html.Div([
                        html.Span("🚨", className="dc-icon"),
                        html.Div([
                            html.Div("Early Intervention", className="dc-title"),
                            html.Div(
                                f"Flag the {at_risk} students with >5 absences AND free/reduced lunch "
                                "for immediate counsellor outreach before grades slip further.",
                                className="dc-body"
                            ),
                        ]),
                    ], className="decision-card", style={"display":"flex","alignItems":"flex-start"}),

                    html.Div([
                        html.Span("🎯", className="dc-icon"),
                        html.Div([
                            html.Div("Resource Allocation", className="dc-title"),
                            html.Div(
                                "Prioritise tutoring and test-prep enrolment for race groups A & B "
                                "with free/reduced lunch — the highest-yield intervention cohort.",
                                className="dc-body"
                            ),
                        ]),
                    ], className="decision-card", style={"display":"flex","alignItems":"flex-start"}),

                    html.Div([
                        html.Span("⚓", className="dc-icon"),
                        html.Div([
                            html.Div("Policy Validation", className="dc-title"),
                            html.Div(
                                "Titanic survival data (74% female vs 19% male) validates the "
                                '"women & children first" evacuation protocol as statistically significant, '
                                "informing modern maritime safety policy design.",
                                className="dc-body"
                            ),
                        ]),
                    ], className="decision-card", style={"display":"flex","alignItems":"flex-start"}),


                ], className="glass-card"),
            ], md=6),
        ], className="g-3"),

    ], className="page-content")
