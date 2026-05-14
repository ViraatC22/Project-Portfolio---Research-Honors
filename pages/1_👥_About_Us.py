"""About Us — PERSONAL category."""

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))

import streamlit as st

from styles import setup_page, page_hero, section

setup_page("About Us", "👥")

page_hero(
    "Personal · Team",
    "About Us",
    "Three high-school researchers at the intersection of AI, biology, and fabrication.",
)

# ---------- Team grid ----------
section("Meet the Team")

team = [
    {
        "initials": "VC",
        "name": "Viraat Chauhan",
        "role": "Simulation & Neural Network Lead",
        "bio": (
            "Designed the PyTorch surrogate model and statistical validation pipeline. "
            "Built the three scaffold-interaction simulators (2.5D Surface, 3D Porous, "
            "3D Structured) and the Plotly dashboards that compare simulated metrics "
            "against published Physarum literature."
        ),
        "focus": "Machine learning · Statistical analysis · Scientific computing",
    },
    {
        "initials": "SI",
        "name": "Shaun Iyer",
        "role": "Fabrication & Wet-Lab Lead",
        "bio": (
            "Owned the physical implementation pipeline — translating AI geometry into "
            "Onshape CAD, tuning print parameters for biocompatible substrates, preparing "
            "the PVA/NaOH hydrogel matrix, and culturing the Physarum plasmodium under "
            "BSL-1 conditions."
        ),
        "focus": "3D printing · Biomaterials · Sterile technique",
    },
    {
        "initials": "SS",
        "name": "Suryansh Sahitya",
        "role": "Computer Vision & Analysis Lead",
        "bio": (
            "Built the CV pipeline that extracts biological network topology from HDR "
            "time-lapse: CLAHE preprocessing, adaptive thresholding vs. Random Forest "
            "segmentation, skeletonization, and graph-theoretic metrics. Ran the morphology "
            "clustering that classified veins into transport highways, branches, and tendrils."
        ),
        "focus": "Computer vision · Graph theory · Image processing",
    },
]

cols = st.columns(3)
for col, member in zip(cols, team):
    with col:
        st.markdown(
            f"""
            <div class="team-card">
                <div class="avatar">{member['initials']}</div>
                <h3>{member['name']}</h3>
                <div class="role">{member['role']}</div>
                <p>{member['bio']}</p>
                <p class="muted" style="margin-top:0.8rem; font-size:0.82rem;">
                    <strong>Focus:</strong> {member['focus']}
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

# ---------- Why this project ----------
section("Why This Project")
st.markdown(
    """
    <div class="info-card">
        <span class="tag">Origin</span>
        <p>
            We started with a simple question: if AI can design proteins and predict drug
            interactions, can it design the physical scaffolding that organoids grow on?
            The literature has plenty of computational promise but very little experimental
            follow-through — so we built both halves of the loop ourselves.
        </p>
    </div>
    <div class="info-card">
        <span class="tag">What we wanted to prove</span>
        <p>
            That a high-school team with a 3D printer, a slime-mold kit, and a laptop could
            close the simulation-to-validation loop on a real tissue-engineering problem —
            and produce results that hold up against published Physarum benchmarks.
        </p>
    </div>
    <div class="info-card">
        <span class="tag">What we learned together</span>
        <p>
            How to argue productively about scope, how to keep wet-lab and dry-lab work
            on parallel tracks without one stalling the other, and how to write code,
            run statistical tests, and prepare cultures with the same level of care.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ---------- Contact ----------
section("Contact")
st.markdown(
    """
    <div class="info-card">
        <p>
            <strong>Project category:</strong> Bioengineering / Tissue Engineering · GSEF 2026<br>
            <strong>Affiliation:</strong> High school research project<br>
            <strong>Reach us:</strong> via the GSEF 2026 organizer contact, or through the
            poster QR on the print-out edition.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)
