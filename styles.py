"""Shared styling and layout helpers for the Digital Portfolio site.

All visual styling for the portfolio runs through this module. Page files call
setup_page() once at the top, then use page_hero() and section() for structure
and the CSS classes (info-card, stat-card, timeline-item, etc.) for content.
"""

import streamlit as st


_CSS = """
<style>
/* ---------- Global typography & layout ---------- */
html, body, [class*="css"] {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
}

.stApp {
    background: linear-gradient(135deg, #f8fafb 0%, #eaf3f5 100%);
}

.block-container {
    padding-top: 1.5rem;
    padding-bottom: 4rem;
    max-width: 1200px;
}

/* Default body text color */
.stApp, .stMarkdown, p, li {
    color: #5b7a82;
}

h1, h2, h3, h4 {
    color: #0e3a47;
    font-weight: 700;
    letter-spacing: -0.01em;
}

/* ---------- Sidebar ---------- */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0e3a47 0%, #1a6a82 100%);
}
section[data-testid="stSidebar"] * {
    color: #eaf3f5 !important;
}
section[data-testid="stSidebar"] a {
    color: #b3e0eb !important;
}

/* ---------- Hero (home page) ---------- */
.home-hero {
    background: linear-gradient(135deg, #0e3a47 0%, #1a6a82 50%, #2a8da8 100%);
    color: #ffffff;
    padding: 4rem 3rem;
    border-radius: 22px;
    margin-bottom: 2.5rem;
    box-shadow: 0 20px 60px rgba(14, 58, 71, 0.25);
    position: relative;
    overflow: hidden;
}
.home-hero::before {
    content: "";
    position: absolute;
    top: -50%;
    right: -10%;
    width: 500px;
    height: 500px;
    background: radial-gradient(circle, rgba(179, 224, 235, 0.18) 0%, transparent 70%);
    border-radius: 50%;
}
.home-hero .eyebrow {
    text-transform: uppercase;
    letter-spacing: 0.25em;
    font-size: 0.78rem;
    color: #b3e0eb;
    margin-bottom: 1rem;
    font-weight: 600;
}
.home-hero h1 {
    color: #ffffff;
    font-size: 3.25rem;
    line-height: 1.05;
    margin: 0 0 1.2rem 0;
    font-weight: 800;
    letter-spacing: -0.02em;
    max-width: 920px;
}
.home-hero .subtitle {
    color: #d8ecf1;
    font-size: 1.15rem;
    line-height: 1.55;
    max-width: 760px;
    margin-bottom: 1.8rem;
}
.home-hero .authors {
    display: inline-block;
    background: rgba(255, 255, 255, 0.12);
    backdrop-filter: blur(8px);
    padding: 0.65rem 1.3rem;
    border-radius: 999px;
    font-size: 0.95rem;
    color: #ffffff;
    border: 1px solid rgba(255, 255, 255, 0.2);
}

/* ---------- Inner page hero ---------- */
.page-hero {
    background: linear-gradient(135deg, #0e3a47 0%, #1a6a82 100%);
    color: #ffffff;
    padding: 2.5rem 2.5rem;
    border-radius: 18px;
    margin-bottom: 2.2rem;
    box-shadow: 0 12px 40px rgba(14, 58, 71, 0.2);
}
.page-hero .category {
    text-transform: uppercase;
    letter-spacing: 0.22em;
    font-size: 0.72rem;
    color: #b3e0eb;
    margin-bottom: 0.7rem;
    font-weight: 600;
}
.page-hero h1 {
    color: #ffffff;
    font-size: 2.3rem;
    line-height: 1.1;
    margin: 0 0 0.7rem 0;
    font-weight: 800;
}
.page-hero .subtitle {
    color: #d8ecf1;
    font-size: 1.05rem;
    margin: 0;
}

/* ---------- Section header ---------- */
.section-title {
    color: #0e3a47;
    font-size: 1.55rem;
    font-weight: 700;
    margin: 2.2rem 0 1.2rem 0;
    padding-bottom: 0.6rem;
    border-bottom: 3px solid #2a8da8;
    display: inline-block;
    padding-right: 1.5rem;
}

/* ---------- Cards ---------- */
.info-card {
    background: #ffffff;
    padding: 1.6rem 1.8rem;
    border-radius: 14px;
    box-shadow: 0 6px 24px rgba(14, 58, 71, 0.08);
    margin-bottom: 1.2rem;
    border-left: 4px solid #2a8da8;
}
.info-card h3 {
    margin: 0 0 0.6rem 0;
    color: #0e3a47;
    font-size: 1.15rem;
}
.info-card p {
    margin: 0.4rem 0;
    color: #5b7a82;
    line-height: 1.55;
}
.info-card .tag {
    display: inline-block;
    background: linear-gradient(135deg, #2a8da8 0%, #1a6a82 100%);
    color: #ffffff;
    font-size: 0.72rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.12em;
    padding: 0.3rem 0.75rem;
    border-radius: 999px;
    margin-bottom: 0.7rem;
}

/* ---------- Stat card ---------- */
.stat-card {
    background: #ffffff;
    padding: 1.4rem 1.2rem;
    border-radius: 14px;
    box-shadow: 0 6px 24px rgba(14, 58, 71, 0.08);
    text-align: center;
    height: 100%;
    border-top: 4px solid #2a8da8;
}
.stat-card .stat-number {
    color: #0e3a47;
    font-size: 2.2rem;
    font-weight: 800;
    line-height: 1;
    margin-bottom: 0.4rem;
    background: linear-gradient(135deg, #0e3a47 0%, #2a8da8 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}
.stat-card .stat-label {
    color: #5b7a82;
    font-size: 0.9rem;
    font-weight: 600;
    margin-bottom: 0.3rem;
}
.stat-card .stat-detail {
    color: #8aa1a8;
    font-size: 0.78rem;
}

/* ---------- Timeline item ---------- */
.timeline-item {
    background: #ffffff;
    padding: 1.2rem 1.5rem;
    border-radius: 12px;
    box-shadow: 0 4px 16px rgba(14, 58, 71, 0.07);
    margin-bottom: 1rem;
    border-left: 4px solid #2a8da8;
}
.timeline-item .step-num {
    display: inline-block;
    background: linear-gradient(135deg, #0e3a47 0%, #2a8da8 100%);
    color: #ffffff;
    width: 32px;
    height: 32px;
    line-height: 32px;
    text-align: center;
    border-radius: 50%;
    font-weight: 700;
    margin-right: 0.8rem;
    font-size: 0.9rem;
}
.timeline-item .step-title {
    color: #0e3a47;
    font-weight: 700;
    font-size: 1.05rem;
}
.timeline-item p {
    margin: 0.6rem 0 0 0;
    color: #5b7a82;
    line-height: 1.55;
}

/* ---------- Team card ---------- */
.team-card {
    background: #ffffff;
    padding: 1.8rem 1.4rem;
    border-radius: 16px;
    box-shadow: 0 8px 28px rgba(14, 58, 71, 0.08);
    text-align: center;
    height: 100%;
}
.team-card .avatar {
    width: 96px;
    height: 96px;
    border-radius: 50%;
    background: linear-gradient(135deg, #2a8da8 0%, #0e3a47 100%);
    color: #ffffff;
    font-size: 2.3rem;
    font-weight: 700;
    line-height: 96px;
    margin: 0 auto 1rem auto;
    box-shadow: 0 6px 18px rgba(42, 141, 168, 0.35);
}
.team-card h3 {
    color: #0e3a47;
    margin: 0.3rem 0 0.3rem 0;
    font-size: 1.2rem;
}
.team-card .role {
    color: #2a8da8;
    font-size: 0.85rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.1em;
    margin-bottom: 0.8rem;
}
.team-card p {
    color: #5b7a82;
    font-size: 0.92rem;
    line-height: 1.55;
}

/* ---------- Quote card ---------- */
.quote-card {
    background: linear-gradient(135deg, #0e3a47 0%, #1a6a82 100%);
    color: #ffffff;
    padding: 2.6rem 2rem 1.6rem 2.6rem;
    border-radius: 14px;
    margin: 1.4rem 0;
    box-shadow: 0 8px 28px rgba(14, 58, 71, 0.2);
    position: relative;
    overflow: hidden;
}
.quote-card::before {
    content: "\\201C";
    position: absolute;
    top: -22px;
    left: 14px;
    font-size: 5.5rem;
    color: rgba(127, 194, 212, 0.35);
    line-height: 1;
    font-family: Georgia, serif;
    pointer-events: none;
}
.quote-card p {
    color: #d8ecf1;
    font-size: 1.05rem;
    line-height: 1.6;
    margin: 0.4rem 0;
    font-style: italic;
}
.quote-card .author {
    color: #b3e0eb;
    font-size: 0.85rem;
    font-style: normal;
    margin-top: 0.8rem;
    font-weight: 600;
}

/* ---------- Phase pills ---------- */
.phase-pill {
    display: inline-block;
    padding: 0.35rem 0.9rem;
    border-radius: 999px;
    font-size: 0.78rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.12em;
    background: linear-gradient(135deg, #2a8da8 0%, #1a6a82 100%);
    color: #ffffff;
    margin-right: 0.5rem;
}
.phase-pill.phase2 {
    background: linear-gradient(135deg, #7fc2d4 0%, #2a8da8 100%);
}
.phase-pill.phase3 {
    background: linear-gradient(135deg, #b3e0eb 0%, #7fc2d4 100%);
    color: #0e3a47;
}

/* ---------- Misc ---------- */
.muted {
    color: #8aa1a8;
    font-size: 0.88rem;
}
.divider {
    height: 1px;
    background: linear-gradient(90deg, transparent, #b3e0eb, transparent);
    margin: 2rem 0;
}
hr {
    border: none;
    height: 1px;
    background: linear-gradient(90deg, transparent, #b3e0eb, transparent);
    margin: 1.6rem 0;
}

/* Streamlit element tweaks */
.stButton > button {
    background: linear-gradient(135deg, #2a8da8 0%, #1a6a82 100%);
    color: #ffffff;
    border: none;
    border-radius: 10px;
    padding: 0.55rem 1.4rem;
    font-weight: 600;
    box-shadow: 0 4px 14px rgba(42, 141, 168, 0.3);
}
.stButton > button:hover {
    background: linear-gradient(135deg, #1a6a82 0%, #0e3a47 100%);
    color: #ffffff;
}
.stDownloadButton > button {
    background: linear-gradient(135deg, #2a8da8 0%, #1a6a82 100%);
    color: #ffffff;
    border: none;
    border-radius: 10px;
    font-weight: 600;
}
</style>
"""


def setup_page(title: str, icon: str = "🧬") -> None:
    """Configure page, inject CSS, and set sidebar branding.

    Call this once at the top of every page (including app.py).
    """
    st.set_page_config(
        page_title=f"Digital Portfolio · {title}",
        page_icon=icon,
        layout="wide",
        initial_sidebar_state="expanded",
    )
    st.markdown(_CSS, unsafe_allow_html=True)
    with st.sidebar:
        st.markdown(
            """
            <div style="padding: 0.5rem 0 1rem 0;">
                <div style="font-size: 1.4rem; font-weight: 800; letter-spacing: -0.01em;">
                    Digital Portfolio
                </div>
                <div style="font-size: 0.8rem; opacity: 0.85; margin-top: 0.3rem;">
                    GSEF 2026 · Neural Network Scaffolds
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )


def page_hero(category: str, title: str, subtitle: str) -> None:
    """Render the gradient banner at the top of an inner page."""
    st.markdown(
        f"""
        <div class="page-hero">
            <div class="category">{category}</div>
            <h1>{title}</h1>
            <p class="subtitle">{subtitle}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def section(title: str) -> None:
    """Render a section header with brand-color underline."""
    st.markdown(f'<div class="section-title">{title}</div>', unsafe_allow_html=True)


# Brand palette exported so pages don't redefine the same hex codes.
PALETTE = {
    "dark": "#0e3a47",
    "mid": "#1a6a82",
    "accent": "#2a8da8",
    "light": "#7fc2d4",
    "lightest": "#b3e0eb",
    "muted": "#8aa1a8",
    "body": "#5b7a82",
    "grid": "#dbe7eb",
}


def style_chart(fig, *, title: str | None = None, height: int = 380, show_legend: bool = True):
    """Apply consistent brand styling and force readable text colors on a Plotly figure.

    Locks the chart to light-background colors regardless of the user's OS theme,
    so titles and axis labels never wash out.
    """
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Inter, -apple-system, sans-serif", color=PALETTE["dark"], size=13),
        title=dict(
            text=title or fig.layout.title.text or "",
            font=dict(family="Inter, sans-serif", color=PALETTE["dark"], size=16),
            x=0.01,
            xanchor="left",
        ),
        height=height,
        margin=dict(l=10, r=10, t=50 if title else 30, b=10),
        legend=dict(
            font=dict(color=PALETTE["dark"], size=12),
            bgcolor="rgba(255,255,255,0.6)",
            bordercolor=PALETTE["grid"],
            borderwidth=0,
        ),
        showlegend=show_legend,
    )
    fig.update_xaxes(
        gridcolor=PALETTE["grid"],
        zerolinecolor=PALETTE["grid"],
        tickfont=dict(color=PALETTE["body"], size=11),
        title_font=dict(color=PALETTE["dark"], size=12),
    )
    fig.update_yaxes(
        gridcolor=PALETTE["grid"],
        zerolinecolor=PALETTE["grid"],
        tickfont=dict(color=PALETTE["body"], size=11),
        title_font=dict(color=PALETTE["dark"], size=12),
    )
    return fig
