"""Dashboard — landing page for the Digital Portfolio.

Data-forward home view: composite validation score, KPI strip, criteria radar,
phase progress, and key chart previews. Detailed analysis lives in the
dedicated tabs in the sidebar.
"""

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

from styles import setup_page, section, style_chart, PALETTE

setup_page("Dashboard", "🧬")

# ---------- Compact hero ----------
st.markdown(
    """
    <div class="home-hero">
        <div class="eyebrow">GSEF 2026 · Live Validation Dashboard</div>
        <h1>Neural Network Based 3D Scaffolds for Organoid Growth</h1>
        <p class="subtitle">
            AI-driven simulation, biocompatible fabrication, and CNN-based network analysis —
            validated against published Physarum benchmarks.
        </p>
        <div class="authors">Viraat Chauhan · Shaun Iyer · Suryansh Sahitya</div>
    </div>
    """,
    unsafe_allow_html=True,
)

# ---------- KPI row ----------
kpi_cols = st.columns(5)
kpis = [
    ("84.1<span style='font-size:1.1rem;'>/100</span>", "Composite Score", "Scaffold validated for biological use"),
    ("43.5", "Growth Rate (mm/hr)", "7.2× over 6.03 mm/hr baseline"),
    ("1.75", "MST Ratio", "Matches Tero et al. (p > 0.05)"),
    ("214", "Junctions Extracted", "Adaptive thresholding · 70 frames"),
    ("p < 0.001", "ANOVA Significance", "Across three simulation models"),
]
for col, (num, label, detail) in zip(kpi_cols, kpis):
    with col:
        st.markdown(
            f"""
            <div class="stat-card">
                <div class="stat-number" style="font-size:1.85rem;">{num}</div>
                <div class="stat-label">{label}</div>
                <div class="stat-detail">{detail}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

# ---------- Composite gauge + criteria radar ----------
section("Validation Snapshot")
gauge_col, radar_col = st.columns([1, 1.2], gap="large")

with gauge_col:
    gauge = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=84.1,
            number={"suffix": " / 100", "font": {"size": 44, "color": PALETTE["dark"]}},
            gauge={
                "axis": {
                    "range": [0, 100],
                    "tickcolor": PALETTE["body"],
                    "tickfont": {"color": PALETTE["body"], "size": 11},
                },
                "bar": {"color": PALETTE["accent"], "thickness": 0.35},
                "bgcolor": "#f8fafb",
                "borderwidth": 0,
                "steps": [
                    {"range": [0, 50], "color": "#eaf3f5"},
                    {"range": [50, 75], "color": PALETTE["lightest"]},
                    {"range": [75, 100], "color": PALETTE["light"]},
                ],
                "threshold": {
                    "line": {"color": PALETTE["dark"], "width": 4},
                    "thickness": 0.85,
                    "value": 84.1,
                },
            },
            title={"text": "Composite Validation Score", "font": {"color": PALETTE["dark"], "size": 14}},
        )
    )
    gauge.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        height=320,
        margin=dict(l=10, r=10, t=40, b=10),
        font=dict(family="Inter, sans-serif", color=PALETTE["dark"]),
    )
    st.plotly_chart(gauge, use_container_width=True)

with radar_col:
    radar_metrics = [
        ("Path Optimization", 86),
        ("Coverage Efficiency", 82),
        ("Network Connectivity", 79),
        ("Growth Stability", 88),
        ("Structural Integrity", 85),
        ("Growth Rate", 91),
        ("Vein Morphology", 81),
    ]
    labels = [m[0] for m in radar_metrics]
    values = [m[1] for m in radar_metrics]
    radar = go.Figure(
        go.Scatterpolar(
            r=values + [values[0]],
            theta=labels + [labels[0]],
            fill="toself",
            fillcolor="rgba(42, 141, 168, 0.22)",
            line=dict(color=PALETTE["accent"], width=3),
            marker=dict(color=PALETTE["dark"], size=7),
        )
    )
    radar.update_layout(
        polar=dict(
            radialaxis=dict(
                visible=True,
                range=[0, 100],
                gridcolor=PALETTE["grid"],
                tickcolor=PALETTE["body"],
                tickfont=dict(color=PALETTE["body"], size=10),
            ),
            angularaxis=dict(
                gridcolor=PALETTE["grid"],
                tickfont=dict(color=PALETTE["dark"], size=11),
            ),
            bgcolor="rgba(0,0,0,0)",
        ),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        height=320,
        margin=dict(l=30, r=30, t=40, b=30),
        showlegend=False,
        font=dict(family="Inter, sans-serif", color=PALETTE["dark"]),
        title=dict(
            text="Criteria Breakdown",
            font=dict(color=PALETTE["dark"], size=14),
            x=0.5,
            xanchor="center",
            y=0.98,
        ),
    )
    st.plotly_chart(radar, use_container_width=True)

# ---------- Key chart: growth-rate sweep ----------
section("Phase I — Optimization Trajectory")
chart_col, status_col = st.columns([1.6, 1], gap="large")

with chart_col:
    growth_df = pd.DataFrame(
        {
            "Configuration": [
                "Baseline",
                "Run 1",
                "Run 5",
                "Run 10",
                "Run 15",
                "Run 19",
            ],
            "Growth Rate (mm/hr)": [6.03, 11.4, 22.7, 31.2, 39.8, 43.46],
        }
    )
    fig_growth = px.bar(
        growth_df,
        x="Configuration",
        y="Growth Rate (mm/hr)",
        color="Growth Rate (mm/hr)",
        color_continuous_scale=[
            [0, PALETTE["lightest"]],
            [0.5, PALETTE["accent"]],
            [1, PALETTE["dark"]],
        ],
    )
    style_chart(fig_growth, title="Growth rate across NN-guided sweeps", height=340)
    fig_growth.update_layout(coloraxis_showscale=False)
    st.plotly_chart(fig_growth, use_container_width=True)

with status_col:
    st.markdown(
        """
        <div class="info-card" style="height:100%;">
            <span class="tag">Status</span>
            <h3 style="margin-top:0.5rem;">Validated · Ready for Phase III</h3>
            <p>
                Final optimized parameters reach a mean growth rate of
                <strong>43.46 mm/hr</strong> — a 7.2× improvement over the untuned baseline.
                ANOVA across simulation architectures: p &lt; 0.001.
            </p>
            <p>
                MST ratio matches Tero et al. exactly (1.75), confirming simulated networks
                reproduce published Physarum transport behavior.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

# ---------- Phase II snapshot ----------
section("Phase II — Computer Vision Output")
cv_col, vein_col = st.columns([1.3, 1], gap="large")

with cv_col:
    seg_df = pd.DataFrame(
        {
            "Metric": ["Junctions", "Edges", "Total Length (mm)", "Avg Width (px)"],
            "Otsu": [185, 229, 838.3, 19.2],
            "Adaptive": [214, 280, 1043.4, 22.4],
        }
    )
    seg_long = seg_df.melt(id_vars="Metric", var_name="Segmentation", value_name="Value")
    fig_seg = px.bar(
        seg_long,
        x="Metric",
        y="Value",
        color="Segmentation",
        barmode="group",
        color_discrete_map={"Otsu": PALETTE["muted"], "Adaptive": PALETTE["accent"]},
    )
    style_chart(fig_seg, title="Adaptive vs. Otsu segmentation", height=340)
    fig_seg.update_layout(
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
    )
    st.plotly_chart(fig_seg, use_container_width=True)

with vein_col:
    vein_df = pd.DataFrame(
        {
            "Vein Type": ["Exploratory", "Major transport", "Minor branches"],
            "Count": [269, 9, 2],
        }
    )
    fig_vein = px.pie(
        vein_df,
        names="Vein Type",
        values="Count",
        color="Vein Type",
        color_discrete_map={
            "Exploratory": PALETTE["light"],
            "Major transport": PALETTE["dark"],
            "Minor branches": PALETTE["accent"],
        },
        hole=0.55,
    )
    fig_vein.update_traces(
        textposition="inside",
        textinfo="percent",
        insidetextorientation="horizontal",
        textfont=dict(color="#ffffff", size=13),
    )
    style_chart(fig_vein, title="Vein morphology mix", height=340)
    fig_vein.update_layout(
        legend=dict(
            orientation="h",
            yanchor="top",
            y=-0.05,
            xanchor="center",
            x=0.5,
            font=dict(color=PALETTE["dark"], size=11),
        )
    )
    st.plotly_chart(fig_vein, use_container_width=True)

# ---------- Project summary cards ----------
section("Project at a Glance")
sum_cols = st.columns(3)
summary_cards = [
    (
        "Problem",
        "Donor-organ shortages and inadequate drug-testing platforms drive demand for "
        "engineered tissues. Traditional scaffolds fall short on mechanical strength, "
        "porosity, and nutrient transport.",
    ),
    (
        "Approach",
        "Neural-network simulation generates and ranks 3D scaffold geometries against "
        "Physarum benchmarks. Top designs are 3D-printed in biocompatible hydrogels and "
        "validated through CNN-based image analysis of slime-mold growth.",
    ),
    (
        "Impact",
        "Validated AI-to-biology loop applies directly to organoid culture, drug screening, "
        "disease modeling, and personalized regenerative medicine — without relying on "
        "animal testing.",
    ),
]
for col, (label, body) in zip(sum_cols, summary_cards):
    with col:
        st.markdown(
            f"""
            <div class="info-card" style="height:100%;">
                <span class="tag">{label}</span>
                <p>{body}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

# ---------- Tab map ----------
section("Explore the Portfolio")
nav_cols = st.columns(4)
nav_items = [
    ("Personal", "About Us", "Meet the three-person research team"),
    ("Process", "Methodology · Timeline", "End-to-end protocol and project schedule"),
    ("Product", "Results · Poster", "Full validation dashboard and GSEF poster"),
    ("Perspective", "Literature · Reflection", "Cited prior work and an honest journal"),
]
for col, (cat, title, body) in zip(nav_cols, nav_items):
    with col:
        st.markdown(
            f"""
            <div class="info-card" style="text-align:center; height:100%;">
                <span class="tag">{cat}</span>
                <h3 style="margin:0.5rem 0 0.3rem 0; font-size:1.05rem;">{title}</h3>
                <p style="font-size:0.85rem;">{body}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

st.markdown('<div style="height: 1.5rem;"></div>', unsafe_allow_html=True)
st.markdown(
    '<p class="muted" style="text-align:center;">'
    "Built with Streamlit · GSEF 2026 Digital Portfolio submission"
    "</p>",
    unsafe_allow_html=True,
)
