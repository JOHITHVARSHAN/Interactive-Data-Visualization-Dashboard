# ── Shared colour palette & chart config ─────────────────────────────────────

# Primary brand colours (dark mode)
BG_DARK     = "#0a0f1e"
BG_CARD     = "rgba(255,255,255,0.04)"
BG_CARD2    = "rgba(255,255,255,0.07)"
CYAN        = "#00d4ff"
VIOLET      = "#7c3aed"
EMERALD     = "#10b981"
AMBER       = "#f59e0b"
PINK        = "#ec4899"
TEXT_MAIN   = "#f0f4ff"
TEXT_MUTED  = "#8899bb"
GRID_COLOR  = "rgba(136,153,187,0.12)"

# Categorical palettes
SURVIVAL_COLORS = {"Survived": EMERALD, "Did Not Survive": "#ef4444"}
SEX_COLORS      = {"Male": CYAN, "Female": PINK, "male": CYAN, "female": PINK}
CLASS_COLORS    = {
    "1st Class": VIOLET,
    "2nd Class": CYAN,
    "3rd Class": AMBER,
}
GRADE_COLORS = {
    "F (<50)":   "#ef4444",
    "D (50-60)": "#f97316",
    "C (60-70)": AMBER,
    "B (70-80)": CYAN,
    "A (80-90)": EMERALD,
    "A+ (90+)":  VIOLET,
}

# ── Shared Plotly layout template ────────────────────────────────────────────
CHART_LAYOUT = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(color=TEXT_MAIN, family="Inter, sans-serif", size=12),
    xaxis=dict(
        gridcolor=GRID_COLOR,
        zerolinecolor=GRID_COLOR,
        tickfont=dict(color=TEXT_MUTED),
    ),
    yaxis=dict(
        gridcolor=GRID_COLOR,
        zerolinecolor=GRID_COLOR,
        tickfont=dict(color=TEXT_MUTED),
    ),
    legend=dict(
        bgcolor="rgba(0,0,0,0)",
        bordercolor=GRID_COLOR,
        font=dict(color=TEXT_MAIN),
    ),
    margin=dict(l=45, r=20, t=50, b=45),
    hoverlabel=dict(
        bgcolor="#1a2035",
        bordercolor=CYAN,
        font=dict(color=TEXT_MAIN, size=12),
    ),
)


def apply_theme(fig):
    """Apply the shared dark-mode theme to a Plotly figure."""
    fig.update_layout(**CHART_LAYOUT)
    return fig
