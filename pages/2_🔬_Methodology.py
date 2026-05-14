"""Methodology — PROCESS category.

Walks through the two-phase research workflow: AI-driven simulation
(Phase I) and physical fabrication + biological validation (Phase II).
"""

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))

import streamlit as st

from styles import setup_page, page_hero, section

setup_page("Methodology", "🔬")

page_hero(
    "Process · Methodology",
    "How the Pipeline Works",
    "Simulation, fabrication, culture, and computer-vision-driven validation — end to end.",
)

# ---------- Phase I ----------
st.markdown('<span class="phase-pill">Phase I</span>', unsafe_allow_html=True)
section("Neural Network Optimization & Simulation")

st.markdown(
    """
    <div class="info-card">
        <span class="tag">Simulation & Modeling</span>
        <p>
            Three scaffold models cover distinct biological-network interactions:
            <strong>2.5D Surface</strong> (pillar-top spreading), <strong>3D Porous</strong>
            (nutrient diffusion through pores), and <strong>3D Structured</strong>
            (directed channel flow). Each simulator outputs per-frame network topology,
            growth dynamics, and spatial-coverage metrics.
        </p>
        <p>
            A PyTorch surrogate model is trained on simulation output to enable rapid
            parameter sweeps with gradient-based sensitivity ranking. An interactive
            neural-network pathway visualization (hierarchical and radial layouts) lets us
            see which input parameters drive each metric.
        </p>
    </div>
    <div class="info-card">
        <span class="tag">Validation & Statistical Analysis</span>
        <p>
            Simulated metrics are compared against published Physarum data (Tero et al.,
            Nakagaki et al.). A Shapiro-Wilk normality test routes the comparison to either
            a two-sample t-test (parametric) or Mann-Whitney U (non-parametric). Cohen's d
            quantifies effect size and a power analysis confirms sample sufficiency.
        </p>
        <p>
            A dashboard with 3D Plotly visualizations renders auto-generated pass/fail
            verdicts per metric — so the team sees at a glance which design candidates clear
            the literature bar before any physical printing begins.
        </p>
    </div>
    <div class="info-card">
        <span class="tag">Export & 3D Fabrication</span>
        <p>
            Multi-format export: PDF reports, CSV time-series, Excel spreadsheets, JSON
            configs, with batch export and ZIP compression. STL export converts 2.5D
            heightmaps into watertight meshes with an automatic solid base for printing.
            A Z-exaggeration slider (up to 500×) amplifies subtle surface features so the
            printer can resolve them.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ---------- Phase II ----------
st.markdown('<span class="phase-pill phase2">Phase II</span>', unsafe_allow_html=True)
section("Fabrication & Biological Validation")

st.markdown(
    """
    <div class="info-card">
        <span class="tag">Scaffold fabrication & culture</span>
        <p>
            The AI-optimized geometry is exported as a watertight STL and printed in
            biocompatible substrate (PVA / collagen / gelatin) with Z-exaggerated surface
            features. The scaffold is post-processed, sterilized, and coated with a hydrogel
            matrix (PVA dissolved in NaOH/DMSO at 20 mg per 2 mL solvent) to support
            organism adhesion.
        </p>
        <p>
            Physarum plasmodium cultured from a Carolina kit is transferred to the scaffold
            with nutrient attractants positioned at target nodes to guide network formation.
            The system is incubated at 37 °C / 5 % CO₂ for a 14-day growth period while an
            HDR camera captures fixed-interval time-lapse.
        </p>
    </div>
    <div class="info-card">
        <span class="tag">Computer vision & network extraction</span>
        <p>
            Each frame is preprocessed with CLAHE brightness/contrast normalization,
            grayscale conversion, and Gaussian denoising. Segmentation isolates slime mold
            from scaffold via adaptive thresholding (Otsu) or a trained Random Forest pixel
            classifier (13-feature vector per pixel).
        </p>
        <p>
            Skeletonization reduces the binary mask to a 1-pixel-wide network, then
            <code>sknw</code> + NetworkX convert the skeleton into nodes (junctions) and edges
            (branches). scikit-learn clustering classifies vein segments by morphology:
            major transport highways, minor branches, and exploratory tendrils.
        </p>
    </div>
    <div class="info-card">
        <span class="tag">Metrics & validation</span>
        <p>
            <strong>Network topology</strong> per frame — junction count, edge count, graph
            density (E/E_max), average node degree, largest connected component.<br>
            <strong>Growth dynamics</strong> over time — expansion rate (mm²/min), path
            efficiency (shortest path / Euclidean distance), time-to-connectivity.<br>
            <strong>Statistical validation</strong> — two-sample t-test at α = 0.05, Cohen's
            d ≥ 0.8 for practical significance, power analysis (β ≥ 0.80) for sufficiency.
        </p>
        <p>
            PCA dimensionality reduction on the 13-metric time-series surfaces dominant
            growth patterns, and Isolation Forest flags anomalous frames automatically.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ---------- 14-step procedure ----------
section("14-Step Scaffold Development Procedure")
st.markdown(
    '<p class="muted">The end-to-end protocol, as designed for replication.</p>',
    unsafe_allow_html=True,
)

steps = [
    ("Generate scaffold geometry", "Use the neural-network simulator to generate optimized 3D scaffold candidates."),
    ("Validate via simulation", "Score each candidate on network efficiency, robustness, and coverage."),
    ("Select final design", "Pick the geometry that satisfies both engineering and printability constraints."),
    ("Convert to CAD", "Import the AI-generated mesh into Onshape for parametric tuning."),
    ("Prepare manufacturing files", "Generate 2D prototype slices and the full-scale print files."),
    ("Print the scaffold", "Fabricate on bioprinter; verify ridge thickness, spacing, and dimensional accuracy."),
    ("Prepare hydrogel matrix", "Dissolve PVA in NaOH/DMSO (20 mg / 2 mL); hydrate with DMEM-based nutrient medium."),
    ("Culture slime mold", "Grow Physarum from the Carolina kit under BSL-1 conditions; prepare for transfer."),
    ("Graft onto scaffold", "Transfer active plasmodium to the hydrated scaffold; confirm stable initial attachment."),
    ("Position imaging rig", "Mount scaffold in the XY-axis imaging system; calibrate camera and lighting."),
    ("Time-lapse capture", "Run continuous or interval HDR imaging across the 14-day growth period."),
    ("CV network extraction", "Process all frames through the CNN-based segmentation + skeletonization pipeline."),
    ("Quantify metrics", "Compute junction count, growth rate, total length, path efficiency per frame."),
    ("Compare vs. simulation", "Run statistical tests against Phase I predictions; iterate the scaffold design."),
]

for idx, (title, body) in enumerate(steps, start=1):
    st.markdown(
        f"""
        <div class="timeline-item">
            <span class="step-num">{idx}</span>
            <span class="step-title">{title}</span>
            <p>{body}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
