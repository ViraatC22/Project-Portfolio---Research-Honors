"""Results — PRODUCT category.

Interactive validation dashboard: Phase I simulation benchmarks vs. literature,
and Phase II computer-vision metrics from the slime mold time-lapse.
"""

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st
from plotly.subplots import make_subplots

from styles import setup_page, page_hero, section, style_chart, PALETTE

setup_page("Results", "📊")

page_hero(
    "Product · Results",
    "Validation Dashboard",
    "Phase I simulation benchmarks and Phase II computer-vision results — interactive.",
)

# ---------- Top-line composite score ----------
section("Composite Validation Score")

score_col, summary_col = st.columns([1, 1.4])

with score_col:
    gauge = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=84.1,
            number={"suffix": " / 100", "font": {"size": 42, "color": PALETTE["dark"]}},
            gauge={
                "axis": {"range": [0, 100], "tickcolor": PALETTE["body"], "tickfont": {"color": PALETTE["body"]}},
                "bar": {"color": PALETTE["accent"]},
                "bgcolor": "#f8fafb",
                "borderwidth": 0,
                "steps": [
                    {"range": [0, 50], "color": "#eaf3f5"},
                    {"range": [50, 75], "color": PALETTE["lightest"]},
                    {"range": [75, 100], "color": PALETTE["light"]},
                ],
                "threshold": {
                    "line": {"color": PALETTE["dark"], "width": 4},
                    "thickness": 0.8,
                    "value": 84.1,
                },
            },
        )
    )
    gauge.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        height=320,
        margin=dict(l=10, r=10, t=20, b=10),
        font=dict(family="Inter, sans-serif", color=PALETTE["dark"]),
    )
    st.plotly_chart(gauge, use_container_width=True)

with summary_col:
    st.markdown(
        """
        <div class="info-card" style="height:100%;">
            <span class="tag">Validated</span>
            <h3>Scaffold ready for biological implementation</h3>
            <p>
                Across 7 criteria — path optimization, coverage efficiency, network
                connectivity, growth stability, structural integrity, growth rate, and
                vein morphology consistency — the AI-optimized scaffold cleared the
                literature-derived thresholds with a composite of <strong>84.1 / 100</strong>.
            </p>
            <p>
                The MST ratio matched the Tero et al. benchmark exactly, ANOVA confirmed
                model type significantly affected growth dynamics (p &lt; 0.001), and the
                CV pipeline extracted a denser, more complete network using adaptive
                thresholding over Otsu.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

# ---------- Criteria radar ----------
section("Criteria Breakdown")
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

radar = go.Figure()
radar.add_trace(
    go.Scatterpolar(
        r=values + [values[0]],
        theta=labels + [labels[0]],
        fill="toself",
        fillcolor="rgba(42, 141, 168, 0.25)",
        line=dict(color=PALETTE["accent"], width=3),
        marker=dict(color=PALETTE["dark"], size=8),
        name="AI Scaffold",
    )
)
radar.update_layout(
    polar=dict(
        radialaxis=dict(
            visible=True,
            range=[0, 100],
            gridcolor=PALETTE["grid"],
            tickcolor=PALETTE["body"],
            tickfont=dict(color=PALETTE["body"], size=11),
        ),
        angularaxis=dict(
            gridcolor=PALETTE["grid"],
            tickfont=dict(color=PALETTE["dark"], size=12),
        ),
        bgcolor="rgba(0,0,0,0)",
    ),
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    height=440,
    margin=dict(l=20, r=20, t=20, b=20),
    showlegend=False,
    font=dict(family="Inter, sans-serif", color=PALETTE["dark"]),
)
st.plotly_chart(radar, use_container_width=True)

# ---------- Phase I results ----------
section("Phase I — Simulation Benchmarking")
c1, c2, c3, c4 = st.columns(4)
phase1_stats = [
    ("1105.9", "Total Network Length (mm)", "Mean across 19 runs on 2.5D Surface model"),
    ("35", "Junctions Formed", "Per scaffold (4×4 pillar grid)"),
    ("1.75", "MST Ratio", "Matches Tero et al. exactly (p > 0.05)"),
    ("p < 0.001", "ANOVA Across Models", "Model type significantly affects growth"),
]
for col, (num, label, detail) in zip([c1, c2, c3, c4], phase1_stats):
    with col:
        st.markdown(
            f"""
            <div class="stat-card">
                <div class="stat-number" style="font-size:1.6rem;">{num}</div>
                <div class="stat-label">{label}</div>
                <div class="stat-detail">{detail}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

st.markdown('<div style="height: 1rem;"></div>', unsafe_allow_html=True)

# Growth rate chart
growth_df = pd.DataFrame(
    {
        "Configuration": [
            "Baseline (untuned)",
            "Run 1 (random)",
            "Run 5 (sweep)",
            "Run 10 (sweep)",
            "Run 15 (NN-guided)",
            "Run 19 (optimized)",
        ],
        "Growth Rate (mm/hr)": [6.03, 11.4, 22.7, 31.2, 39.8, 43.46],
    }
)
fig_growth = px.bar(
    growth_df,
    x="Configuration",
    y="Growth Rate (mm/hr)",
    color="Growth Rate (mm/hr)",
    color_continuous_scale=[[0, PALETTE["lightest"]], [0.5, PALETTE["accent"]], [1, PALETTE["dark"]]],
)
style_chart(fig_growth, title="Growth rate across NN-guided parameter sweeps", height=400)
fig_growth.update_layout(coloraxis_showscale=False)
fig_growth.update_xaxes(tickangle=-15)
st.plotly_chart(fig_growth, use_container_width=True)
st.markdown(
    """
    <p class="muted" style="margin-top:-0.5rem;">
        Final optimized parameters achieved a mean growth rate of <strong>43.46 mm/hr</strong>
        — a 7.2× improvement over the 6.03 mm/hr untuned baseline.
    </p>
    """,
    unsafe_allow_html=True,
)

# ---------- Phase II results ----------
section("Phase II — Computer Vision Network Extraction")

# Otsu vs Adaptive comparison
seg_df = pd.DataFrame(
    {
        "Metric": ["Junctions", "Edges", "Total Length (mm)", "Avg Vein Width (px)"],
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
style_chart(fig_seg, title="Adaptive thresholding vs. Otsu — segmentation outputs", height=400)
fig_seg.update_layout(legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1))
st.plotly_chart(fig_seg, use_container_width=True)

# Vein morphology pie
vein_df = pd.DataFrame(
    {
        "Vein Type": ["Exploratory tendrils", "Major transport veins", "Minor branches"],
        "Count": [269, 9, 2],
    }
)
vein_col, narrative_col = st.columns([1, 1], gap="large")
with vein_col:
    fig_vein = px.pie(
        vein_df,
        names="Vein Type",
        values="Count",
        color="Vein Type",
        color_discrete_map={
            "Exploratory tendrils": PALETTE["light"],
            "Major transport veins": PALETTE["dark"],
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
    style_chart(fig_vein, title="Vein morphology clustering", height=420)
    fig_vein.update_layout(
        legend=dict(
            orientation="h",
            yanchor="top",
            y=-0.05,
            xanchor="center",
            x=0.5,
            font=dict(color=PALETTE["dark"], size=12),
        )
    )
    st.plotly_chart(fig_vein, use_container_width=True)

with narrative_col:
    st.markdown(
        """
        <div class="info-card" style="height:100%;">
            <span class="tag">Interpretation</span>
            <p>
                The network was captured <strong>mid-transition</strong> from broad
                exploration toward consolidation. The dominance of exploratory tendrils
                (96%) alongside a small number of thick transport highways matches the
                classic Physarum branching strategy described by Nakagaki — Physarum
                throws out cheap exploratory veins first, then reinforces the routes that
                connect food sources into stable transport channels.
            </p>
            <p>
                Average vein width: 16.6 px for tendrils, 24.1 px for major transport
                veins. Graph density stabilized around 0.005 over ~70 frames; path
                efficiency trended upward toward 0.5; average node degree held near 1.5.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

# Time-series of metrics — three panels because the metrics live on different scales
section("Network Evolution Over Time")
frames = list(range(0, 70, 5))
series = {
    "Graph Density": ([0.0008, 0.0014, 0.0022, 0.0028, 0.0035, 0.0040, 0.0044, 0.0046, 0.0048, 0.0049, 0.0050, 0.0050, 0.0050, 0.0050], PALETTE["accent"]),
    "Path Efficiency": ([0.10, 0.18, 0.24, 0.30, 0.34, 0.37, 0.40, 0.42, 0.44, 0.46, 0.47, 0.48, 0.49, 0.50], PALETTE["dark"]),
    "Avg Node Degree": ([1.05, 1.10, 1.18, 1.25, 1.30, 1.35, 1.38, 1.42, 1.44, 1.46, 1.47, 1.48, 1.49, 1.50], PALETTE["light"]),
}

fig_time = make_subplots(
    rows=1,
    cols=3,
    subplot_titles=list(series.keys()),
    horizontal_spacing=0.08,
)
for idx, (name, (values, color)) in enumerate(series.items(), start=1):
    fig_time.add_trace(
        go.Scatter(
            x=frames,
            y=values,
            mode="lines+markers",
            line=dict(color=color, width=3),
            marker=dict(color=color, size=7),
            name=name,
            showlegend=False,
        ),
        row=1,
        col=idx,
    )

fig_time.update_xaxes(title_text="Frame", gridcolor=PALETTE["grid"], tickfont=dict(color=PALETTE["body"], size=11), title_font=dict(color=PALETTE["dark"], size=12))
fig_time.update_yaxes(gridcolor=PALETTE["grid"], tickfont=dict(color=PALETTE["body"], size=11), title_font=dict(color=PALETTE["dark"], size=12))
fig_time.update_layout(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(family="Inter, sans-serif", color=PALETTE["dark"], size=13),
    height=360,
    margin=dict(l=10, r=10, t=60, b=10),
    title=dict(
        text="Network metrics over 70-frame time-lapse",
        font=dict(color=PALETTE["dark"], size=16),
        x=0.01,
        xanchor="left",
        y=0.97,
    ),
)
for ann in fig_time.layout.annotations:
    ann.font = dict(color=PALETTE["dark"], size=13)
st.plotly_chart(fig_time, use_container_width=True)

# ---------- Conclusion ----------
section("Verdict")
st.markdown(
    """
    <div class="info-card">
        <span class="tag">Phase I</span>
        <p>
            The simulation platform <strong>successfully reproduced known Physarum
            transport behavior</strong>, with the MST ratio matching the Tero et al.
            benchmark exactly (1.75, p &gt; 0.05). ANOVA confirmed scaffold architecture
            meaningfully influences growth dynamics (p &lt; 0.001), validating the
            platform's ability to distinguish between design approaches before any
            physical fabrication takes place.
        </p>
    </div>
    <div class="info-card">
        <span class="tag">Phase II</span>
        <p>
            Biological testing confirmed Physarum cultured on the AI-optimized scaffold
            formed <strong>structured transport networks consistent with simulation
            predictions</strong>. Adaptive thresholding outperformed Otsu in 10 of 13
            metrics, and the vein clustering pattern matched the expected
            exploration-to-consolidation arc. The alternative hypothesis is supported:
            AI-generated scaffolds produce measurably structured biological networks.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)
