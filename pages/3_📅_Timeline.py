"""Timeline — PROCESS category.

Project timeline across simulation, fabrication, and validation phases.
"""

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))

import pandas as pd
import plotly.express as px
import streamlit as st

from styles import setup_page, page_hero, section, style_chart, PALETTE

setup_page("Timeline", "📅")

page_hero(
    "Process · Timeline",
    "Project Timeline",
    "How the project unfolded — from background reading to validated scaffold.",
)

# ---------- Visual timeline (Gantt) ----------
section("Phase Overview")
gantt = pd.DataFrame(
    [
        {"Task": "Literature review", "Start": "2025-09-01", "Finish": "2025-10-05", "Phase": "Setup"},
        {"Task": "Simulation platform build", "Start": "2025-10-01", "Finish": "2025-12-10", "Phase": "Phase I"},
        {"Task": "Surrogate model training", "Start": "2025-11-15", "Finish": "2026-01-15", "Phase": "Phase I"},
        {"Task": "Statistical validation", "Start": "2026-01-10", "Finish": "2026-02-15", "Phase": "Phase I"},
        {"Task": "Scaffold CAD & printing", "Start": "2026-01-20", "Finish": "2026-03-05", "Phase": "Phase II"},
        {"Task": "Hydrogel prep & culture", "Start": "2026-02-15", "Finish": "2026-03-20", "Phase": "Phase II"},
        {"Task": "14-day time-lapse run", "Start": "2026-03-10", "Finish": "2026-03-24", "Phase": "Phase II"},
        {"Task": "CV pipeline & analysis", "Start": "2026-03-20", "Finish": "2026-04-25", "Phase": "Phase II"},
        {"Task": "Poster & write-up", "Start": "2026-04-15", "Finish": "2026-05-10", "Phase": "Deliverables"},
        {"Task": "Portfolio site", "Start": "2026-05-05", "Finish": "2026-05-13", "Phase": "Deliverables"},
    ]
)

color_map = {
    "Setup": PALETTE["muted"],
    "Phase I": PALETTE["accent"],
    "Phase II": PALETTE["mid"],
    "Deliverables": PALETTE["light"],
}

fig = px.timeline(
    gantt,
    x_start="Start",
    x_end="Finish",
    y="Task",
    color="Phase",
    color_discrete_map=color_map,
)
fig.update_yaxes(autorange="reversed", title="")
style_chart(fig, title="Project schedule across phases", height=480)
fig.update_layout(legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1))
st.plotly_chart(fig, use_container_width=True)

# ---------- Milestones ----------
section("Key Milestones")

milestones = [
    (
        "September 2025",
        "Project kickoff",
        "Scoped the question — can a neural network design a scaffold that grows a "
        "structurally measurable biological network? — and lined up Physarum benchmarks "
        "from Tero and Nakagaki as our literature comparison points.",
    ),
    (
        "November 2025",
        "First simulation prototypes",
        "2.5D Surface model running with pillar-grid sweeps. Caught a bug where the "
        "MST ratio was being computed before pruning — output looked great until we "
        "compared against literature and realized why.",
    ),
    (
        "January 2026",
        "Surrogate model trained",
        "PyTorch surrogate converged on a 19-run dataset. Gradient-based sensitivity "
        "showed pillar adhesion and channel width were the two dominant parameters — "
        "guided everything we printed afterward.",
    ),
    (
        "February 2026",
        "Statistical validation passes",
        "MST ratio = 1.75 with no significant difference vs. Tero et al. (p > 0.05). "
        "ANOVA across the three simulation architectures p < 0.001, confirming each "
        "model produces meaningfully different networks.",
    ),
    (
        "March 2026",
        "First scaffold print + slime mold transfer",
        "PVA / NaOH-DMSO hydrogel coating worked on the third try. Plasmodium took "
        "hold within 36 hours. The 14-day time-lapse ran without contamination.",
    ),
    (
        "April 2026",
        "CV pipeline outputs full network",
        "Adaptive thresholding beat Otsu in 10 of 13 metrics. Vein morphology "
        "clustering identified 269 exploratory tendrils, 9 major transport veins, "
        "and 2 minor branches — matching the exploration-to-consolidation pattern "
        "predicted by the simulation.",
    ),
    (
        "May 2026",
        "Composite score: 84.1 / 100",
        "Scaffold validated and ready for biological implementation. Portfolio "
        "submitted to GSEF 2026.",
    ),
]

for date, title, body in milestones:
    st.markdown(
        f"""
        <div class="timeline-item">
            <span class="step-num">●</span>
            <span class="step-title">{title}</span>
            <span class="muted" style="margin-left:0.8rem;">— {date}</span>
            <p>{body}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

# ---------- Looking forward ----------
section("Where It Goes Next")
st.markdown(
    """
    <div class="info-card">
        <span class="phase-pill phase3">Phase III</span>
        <h3 style="margin-top:0.8rem;">Mammalian cell translation</h3>
        <p>
            With the simulation-to-Physarum loop validated, the next phase moves to human
            cell culture — HeLa and HEK-293 lines on the same top-performing scaffold
            geometries. Targets: ≥ 85 % viability via MTT assay, colony-formation rate, and
            maturation-marker expression across ≥ 10 trials per scaffold type, at α = 0.05
            and Cohen's d ≥ 0.8.
        </p>
        <p>
            Biological performance data feeds back into the scaffold-generation model,
            closing the optimization loop. From there: full 3D porous and channel-flow
            architectures via multi-material printing, working toward functional organoid
            tissue suitable for transplant viability studies.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)
