"""Literature — PERSPECTIVE category.

Annotated bibliography: the prior work that grounds the project's
hypotheses, methods, and benchmarks.
"""

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))

import streamlit as st

from styles import setup_page, page_hero, section

setup_page("Literature", "📚")

page_hero(
    "Perspective · Literature",
    "Literature & Stats Behind the Work",
    "The prior research that anchors our hypotheses, methods, and benchmarks.",
)

# ---------- Why this literature matters ----------
section("How We Use the Literature")
st.markdown(
    """
    <div class="info-card">
        <p>
            Two literature threads drive this project. The <strong>scaffold materials</strong>
            line — alginate, gelatin, methacrylamide modifications — defines the
            biocompatibility, mechanical, and rheological baselines we're trying to beat.
            The <strong>Physarum network</strong> line — Tero, Nakagaki — gives us the
            mathematical benchmarks (MST ratio, path efficiency, transport-network
            topology) that we use to validate our simulator before any printing happens.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ---------- Stats from the literature ----------
section("Benchmark Statistics We Tested Against")
c1, c2, c3 = st.columns(3)
benchmarks = [
    ("1.75", "MST Ratio (Tero et al.)", "Minimum spanning tree / total network length — efficiency baseline for Physarum-derived transport networks."),
    ("~550 mm", "Network Length Baseline", "Typical total network length observed in published Physarum cultures at comparable scale."),
    ("≥ 0.85", "Connected-Area Target", "Connected scaffold area threshold drawn from comparable tissue-engineering coverage studies."),
]
for col, (num, label, detail) in zip([c1, c2, c3], benchmarks):
    with col:
        st.markdown(
            f"""
            <div class="stat-card">
                <div class="stat-number" style="font-size:1.8rem;">{num}</div>
                <div class="stat-label">{label}</div>
                <div class="stat-detail">{detail}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

# ---------- Annotated citations ----------
section("Annotated Bibliography")

citations = [
    {
        "tag": "Materials",
        "ref": "Bouhadir, K. H., Lee, K. Y., Alsberg, E., Damm, K. L., Anderson, K. W., & Mooney, D. J. (2001). Degradation of partially oxidized alginate and its potential application for tissue engineering. *Biotechnology Progress*, 17(5), 945–950.",
        "doi": "https://doi.org/10.1021/bp010070p",
        "why": "Establishes the degradation profile of partially oxidized alginate — informed our choice of degradable polymer chemistries when planning scaffold longevity for organoid culture.",
    },
    {
        "tag": "Materials",
        "ref": "Charbonier, F. W., Zamani, M., & Pioletti, D. P. (2021). Alginate hydrogels for three-dimensional cell culture. *Current Protocols*, 1(2), e124.",
        "doi": "https://doi.org/10.1002/cpz1.124",
        "why": "Modern protocol reference for 3D alginate culture. Guided our hydrogel handling and crosslinking choices when coating the printed PVA scaffold.",
    },
    {
        "tag": "Materials",
        "ref": "Kuo, C. K., & Ma, P. X. (2001). Ionically crosslinked alginate hydrogels as scaffolds for tissue engineering: Part 1. *Biomaterials*, 22(6), 511–521.",
        "doi": "https://doi.org/10.1016/S0142-9612(00)00201-5",
        "why": "Connects gelation chemistry to mechanical properties — the foundation for predicting how our scaffold's printed geometry will translate into post-coating stiffness.",
    },
    {
        "tag": "Materials",
        "ref": "Lee, K. Y., & Mooney, D. J. (2012). Alginate: Properties and biomedical applications. *Progress in Polymer Science*, 37(1), 106–126.",
        "doi": "https://doi.org/10.1016/j.progpolymsci.2011.06.003",
        "why": "Comprehensive review we returned to repeatedly when justifying material choices in the introduction and during print failure debugging.",
    },
    {
        "tag": "Materials",
        "ref": "Sakai, S., Hashimoto, I., Kawakami, K., & Kurimoto, R. (2009). Design of gelatin/alginate hydrogel beads for cell encapsulation. *Biomaterials*, 30(20), 3371–3377.",
        "doi": "https://doi.org/10.1016/j.biomaterials.2009.03.020",
        "why": "Gelatin/alginate composite design — informs Phase III plans for multi-material printing of organoid-supporting scaffolds with controlled diffusion.",
    },
    {
        "tag": "Materials",
        "ref": "Van Den Bulcke, A. I., Bogdanov, B., De Rooze, N., Schacht, E. H., Cornelissen, M., & Berghmans, H. (2000). Structural and rheological properties of methacrylamide-modified gelatin hydrogels. *Biomacromolecules*, 1(1), 31–38.",
        "doi": "https://doi.org/10.1021/bm990017d",
        "why": "Methacrylamide-gelatin (GelMA) is a likely next material once we transition to mammalian cell lines — this paper establishes the structural/rheological characterization framework we'll reuse.",
    },
    {
        "tag": "Benchmarks",
        "ref": "Tero, A., et al. — referenced for transport-network efficiency in Physarum polycephalum.",
        "doi": "",
        "why": "Source of the MST-ratio benchmark (1.75) we matched in Phase I simulation. Validates that our simulator produces biologically realistic network topologies before we commit to physical fabrication.",
    },
    {
        "tag": "Benchmarks",
        "ref": "Nakagaki, T., et al. — referenced for Physarum branching and consolidation behavior.",
        "doi": "",
        "why": "Provides the framing for interpreting Phase II vein-morphology clustering. The exploration → consolidation transition we observed in the 70-frame time-lapse matches the dynamics described in this line of work.",
    },
    {
        "tag": "AI / scaffolds",
        "ref": "Dave et al. (2025) — neural-network-driven scaffold design (cited in introduction).",
        "doi": "",
        "why": "Recent work highlighting the promise of AI-designed scaffolds. The gap in this literature — limited experimental validation — is exactly the gap our Phase II is built to fill.",
    },
    {
        "tag": "Context",
        "ref": "Wu (2022) — limitations of current collagen/gelatin/aerogel scaffolds.",
        "doi": "",
        "why": "Frames the motivation: traditional scaffold materials remain limited in mechanical strength, porosity customization, and long-term stability. Justifies why AI-driven optimization is worth pursuing.",
    },
    {
        "tag": "Context",
        "ref": "CDC (n.d.) — limits of animal models and 2D cultures for human biology.",
        "doi": "",
        "why": "Public-health framing for the broader stakes — donor-organ shortages and the inadequacy of current preclinical models. Anchors the project's significance beyond proof-of-concept.",
    },
]

for c in citations:
    doi_block = (
        f'<p class="muted" style="margin-top:0.4rem;"><a href="{c["doi"]}" target="_blank">{c["doi"]}</a></p>'
        if c["doi"]
        else ""
    )
    st.markdown(
        f"""
        <div class="info-card">
            <span class="tag">{c['tag']}</span>
            <p>{c['ref']}</p>
            {doi_block}
            <p style="margin-top:0.6rem;"><strong>Why it matters here:</strong> {c['why']}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

# ---------- Statistical methods ----------
section("Statistical Methods (Reference)")
st.markdown(
    """
    <div class="info-card">
        <span class="tag">Tests used</span>
        <p>
            <strong>Shapiro-Wilk</strong> — normality screen on each metric before
            choosing parametric vs. non-parametric comparison.<br>
            <strong>Two-sample t-test</strong> (α = 0.05) — when normality holds.<br>
            <strong>Mann-Whitney U</strong> — when normality is rejected.<br>
            <strong>ANOVA</strong> — across the three simulation architectures
            (p &lt; 0.001 in our runs).<br>
            <strong>Cohen's d</strong> — effect-size estimate; ≥ 0.8 required for practical
            significance.<br>
            <strong>Power analysis</strong> — β ≥ 0.80 target to confirm sample sufficiency.<br>
            <strong>PCA + Isolation Forest</strong> — dimensionality reduction over the
            13-metric time-series; anomalous frames flagged for manual review.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)
