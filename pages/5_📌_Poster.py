"""Poster — PRODUCT category.

Renders the GSEF 2026 poster pages and offers a PDF download.
Drop the source PDF at assets/GSEF_Poster_2026.pdf and the page renders
(1200px wide PNGs) at assets/images/poster_page1_web.png and poster_page2_web.png
to display the visual previews.
"""

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))

import streamlit as st

from styles import setup_page, page_hero, section

setup_page("Poster", "📌")

page_hero(
    "Product · Poster",
    "GSEF 2026 Poster",
    "The full scientific poster — procedure, results, hypotheses, and works cited.",
)

ASSET_DIR = Path(__file__).parent.parent / "assets"
PDF_PATH = ASSET_DIR / "GSEF_Poster_2026.pdf"
PAGE1_IMG = ASSET_DIR / "images" / "poster_page1_web.png"
PAGE2_IMG = ASSET_DIR / "images" / "poster_page2_web.png"

# ---------- Download CTA ----------
section("Download")
dl_col, info_col = st.columns([1, 2])
with dl_col:
    if PDF_PATH.exists():
        with open(PDF_PATH, "rb") as f:
            st.download_button(
                label="📥 Download full poster (PDF)",
                data=f.read(),
                file_name="GSEF_Poster_2026.pdf",
                mime="application/pdf",
                use_container_width=True,
            )
    else:
        st.info(
            "Drop the source PDF at `assets/GSEF_Poster_2026.pdf` to enable the download button."
        )
with info_col:
    st.markdown(
        """
        <div class="info-card">
            <p>
                <strong>Two pages.</strong> Page 1 is the visual procedure + phase-by-phase
                breakdown. Page 2 carries the introduction, hypotheses, results narrative,
                conclusion, future-research plan, and works cited.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

# ---------- Page 1 ----------
section("Page 1 — Procedure & Phases")
if PAGE1_IMG.exists():
    st.image(str(PAGE1_IMG), use_container_width=True)
else:
    st.markdown(
        """
        <div class="info-card">
            <span class="tag">Image placeholder</span>
            <p>
                Add a 1200 px-wide render of poster page 1 at
                <code>assets/images/poster_page1_web.png</code> to display the visual preview here.
                Until then, the textual outline below covers the same content.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.markdown(
    """
    <div class="info-card">
        <span class="tag">Scaffold Development Procedure</span>
        <p>
            Fourteen sequential steps from neural-network geometry generation through CAD
            conversion, 3D printing, hydrogel preparation, BSL-1 culture, scaffold grafting,
            time-lapse imaging, and CV-based network quantification. (See the Methodology
            page for the full numbered list.)
        </p>
    </div>
    <div class="info-card">
        <span class="tag">Phase I · Neural Network Optimization & Simulation</span>
        <p>
            Three simulator architectures (2.5D Surface, 3D Porous, 3D Structured), PyTorch
            surrogate-driven parameter sweeps, statistical comparison against Tero and
            Nakagaki benchmarks, and STL export with Z-exaggeration for fabrication.
        </p>
    </div>
    <div class="info-card">
        <span class="tag">Phase II · Physical Implementation & Scaffold Preparation</span>
        <p>
            STL → bioprinter (PVA / collagen / gelatin) → sterilization → PVA/NaOH/DMSO
            hydrogel coating → Physarum transfer → 14-day incubation at 37 °C / 5 % CO₂ →
            HDR time-lapse capture → CV pipeline input.
        </p>
    </div>
    <div class="info-card">
        <span class="tag">Phase II · Experimental Biological Validation</span>
        <p>
            CLAHE preprocessing, adaptive thresholding vs. Random Forest segmentation,
            skeletonization, sknw + NetworkX graph extraction, scikit-learn vein clustering,
            PCA on 13-metric time-series, Isolation Forest anomaly flagging.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ---------- Page 2 ----------
section("Page 2 — Hypotheses, Results & References")
if PAGE2_IMG.exists():
    st.image(str(PAGE2_IMG), use_container_width=True)
else:
    st.markdown(
        """
        <div class="info-card">
            <span class="tag">Image placeholder</span>
            <p>
                Add a 1200 px-wide render of poster page 2 at
                <code>assets/images/poster_page2_web.png</code> to display the visual preview here.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.markdown(
    """
    <div class="info-card">
        <span class="tag">Introduction</span>
        <p>
            Tissue engineering addresses donor-organ shortages and the limits of 2D culture
            and animal models. Current scaffolds (collagen, gelatin, aerogels) struggle with
            mechanical strength, porosity, and long-term stability. Neural-network-driven
            scaffold design has been highlighted in emerging literature but rarely validated
            experimentally — this project closes that loop.
        </p>
    </div>
    <div class="info-card">
        <span class="tag">Hypotheses & Aims</span>
        <p>
            <strong>Phase I aim:</strong> develop and validate an AI-driven simulation platform
            against published Physarum benchmarks.<br>
            <strong>Phase II H₁:</strong> AI-generated scaffolds support more efficient
            biological transport-network formation than traditional scaffolds (μ<sub>AI</sub> &gt;
            μ<sub>Trad</sub>, α = 0.05, Cohen's d ≥ 0.8, power β ≥ 0.80).
        </p>
    </div>
    <div class="info-card">
        <span class="tag">Results & Conclusion</span>
        <p>
            MST ratio = 1.75 (matches Tero et al.); ANOVA across simulation models
            p &lt; 0.001; adaptive thresholding outperformed Otsu in 10 of 13 CV metrics;
            vein clustering captured the exploration-to-consolidation transition; composite
            validation score = 84.1 / 100. Alternative hypothesis supported.
        </p>
    </div>
    <div class="info-card">
        <span class="tag">Future Research</span>
        <p>
            Transition from Physarum to mammalian cell lines (HeLa, HEK-293) with MTT viability
            assays (target ≥ 85 %), colony formation, and maturation-marker expression.
            Feed biological outcomes back into the scaffold-generation model to close the
            optimization loop. Scale to multi-material 3D porous and channel-flow scaffolds
            toward transplant-viability studies.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ---------- Works cited summary ----------
section("Works Cited")
st.markdown(
    """
    <div class="info-card">
        <p><strong>Bouhadir et al. (2001).</strong> Degradation of partially oxidized alginate. <em>Biotechnology Progress</em>, 17(5), 945–950.</p>
        <p><strong>Charbonier et al. (2021).</strong> Alginate hydrogels for 3D cell culture. <em>Current Protocols</em>, 1(2), e124.</p>
        <p><strong>Kuo & Ma (2001).</strong> Ionically crosslinked alginate hydrogels. <em>Biomaterials</em>, 22(6), 511–521.</p>
        <p><strong>Lee & Mooney (2012).</strong> Alginate: properties and biomedical applications. <em>Progress in Polymer Science</em>, 37(1), 106–126.</p>
        <p><strong>Sakai et al. (2009).</strong> Gelatin/alginate hydrogel beads for cell encapsulation. <em>Biomaterials</em>, 30(20), 3371–3377.</p>
        <p><strong>Van Den Bulcke et al. (2000).</strong> Methacrylamide-modified gelatin hydrogels. <em>Biomacromolecules</em>, 1(1), 31–38.</p>
        <p class="muted" style="margin-top:1rem;">
            Phase I benchmarks reference Physarum-network analyses by Tero et al. and
            Nakagaki et al., used as comparison values for the MST ratio and transport-efficiency
            tests.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)
