"""Reflection — PERSPECTIVE category.

Honest project journal: what we learned, what broke, and what we'd do differently.
"""

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))

import streamlit as st

from styles import setup_page, page_hero, section

setup_page("Reflection", "💭")

page_hero(
    "Perspective · Reflection",
    "Reflection & Journal",
    "An honest look back — what worked, what broke, and what we'd do differently.",
)

# ---------- Pull quote ----------
st.markdown(
    """
    <div class="quote-card">
        <p>
            The hardest part wasn't the code or the cultures — it was building enough trust
            in our own simulator to print something on the strength of it. The moment our
            MST ratio came in at 1.75 with no significant difference from Tero, we knew the
            scaffold was worth fabricating.
        </p>
        <p class="author">— The team</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ---------- What we learned ----------
section("What We Learned")
st.markdown(
    """
    <div class="info-card">
        <span class="tag">Technical</span>
        <p>
            <strong>Adaptive thresholding beats Otsu when the imaging conditions vary.</strong>
            We expected Otsu to do most of the work because it's the textbook choice — in
            practice, slime mold contrast drifted enough across the 14-day time-lapse that
            Otsu lost edges on every other frame. Adaptive thresholding handled it without
            re-tuning. The 10-of-13 metric win was decisive.
        </p>
        <p>
            <strong>Statistical significance ≠ practical significance.</strong> Cohen's d and
            power analysis matter as much as p-values. A few of our early "wins" were
            statistically significant at α = 0.05 but had Cohen's d well under 0.8 — we
            stopped reporting them as positive results once we built that habit.
        </p>
    </div>
    <div class="info-card">
        <span class="tag">Research practice</span>
        <p>
            <strong>Benchmark before you build.</strong> The MST-ratio comparison against
            Tero et al. was the single most useful thing we did in Phase I. Without it we'd
            have no way to know whether the simulator was producing realistic networks or
            just plausible-looking ones. Anchor every simulation to a known measurement.
        </p>
        <p>
            <strong>Parallel tracks beat sequential ones.</strong> Once we let dry-lab and
            wet-lab work proceed independently — with the surrogate model as the contract
            between them — neither side stalled waiting on the other. Phase I refinements
            kept happening even while Phase II cultures were running.
        </p>
    </div>
    <div class="info-card">
        <span class="tag">Team</span>
        <p>
            Three people forced us to be explicit about who owns what — there was no room
            for a generalist who knows-a-bit-of-everything. Splitting cleanly into
            simulation, fabrication, and CV meant we could each go deep, but the weekly
            sync to align interfaces was non-negotiable. When we skipped a sync, the next
            sync ate twice as much time.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ---------- What broke ----------
section("What Broke (Honest Edition)")
st.markdown(
    """
    <div class="info-card">
        <span class="tag">Simulation</span>
        <p>
            The MST ratio bug we caught in November — computed before pruning — would have
            made the simulator look perfectly aligned with literature for entirely the wrong
            reason. Five days of work invalidated. The lesson: validate intermediate outputs
            against expected values, not just the final number.
        </p>
    </div>
    <div class="info-card">
        <span class="tag">Fabrication</span>
        <p>
            The PVA/NaOH/DMSO hydrogel coating failed on the first two attempts — concentration
            too high, mixing too fast, scaffold not pre-wetted. We dialed it in by the third
            attempt (20 mg per 2 mL solvent, slow hydration). Worth keeping the failure log
            around for the next round of materials work.
        </p>
    </div>
    <div class="info-card">
        <span class="tag">Computer vision</span>
        <p>
            Our first Random Forest pixel classifier was trained on too few hand-labeled
            frames and over-fit to early-growth imagery. By frame 50 it was missing thin
            tendrils entirely. Adaptive thresholding ended up being the practical winner —
            simpler, more robust, no labeling burden.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ---------- What we'd do differently ----------
section("What We'd Do Differently")
st.markdown(
    """
    <div class="info-card">
        <p>
            <strong>Run more replicates per simulation configuration.</strong> 19 runs got
            us a clean ANOVA result, but a few of the per-metric comparisons had wide CIs.
            With another week we'd target n = 30 per configuration for the Phase III
            mammalian-cell follow-up.
        </p>
        <p>
            <strong>Build the CV pipeline before the time-lapse, not in parallel with it.</strong>
            We were still tuning segmentation when the first frames came in. Some of the
            early-growth detail we now wish we had at higher fidelity was already past us
            by the time we knew what to look for.
        </p>
        <p>
            <strong>Print a 2D prototype before committing to a 3D-printed scaffold.</strong>
            We added this step to the procedure mid-project — should have been step 1.
            A 2D test confirmed the channel widths printed correctly before we burned
            material on the full 3D structure.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ---------- Journal entries ----------
section("Project Journal")
entries = [
    {
        "date": "Oct 14, 2025",
        "title": "Started reading the Physarum literature",
        "body": "Hit Tero, Nakagaki, and a handful of newer reviews. The MST-ratio benchmark stuck out as a clean, single-number target we could aim our simulator at. Picked Physarum as the model organism because the imaging is forgiving and the network is large enough to extract reliably.",
    },
    {
        "date": "Nov 02, 2025",
        "title": "First 2.5D Surface model running",
        "body": "Pillar-grid sweeps produce plausible-looking networks. MST ratio comes in at 1.92 — too high. Suspect we're not pruning unused branches before computing it. Going to verify against a known test case tomorrow.",
    },
    {
        "date": "Nov 08, 2025",
        "title": "MST ratio bug fixed",
        "body": "Pruning order was wrong — computing MST on the raw skeleton instead of the post-pruning graph. After fix, ratio drops into the 1.6-1.8 range across configurations. Lined up with Tero's 1.75 within rounding for the optimized configuration.",
    },
    {
        "date": "Jan 22, 2026",
        "title": "Surrogate model converged",
        "body": "PyTorch surrogate on the 19-run dataset hits acceptable train/val loss. Gradient sensitivity says pillar adhesion and channel width dominate. Hand off to Shaun for CAD/print planning.",
    },
    {
        "date": "Feb 18, 2026",
        "title": "ANOVA passes p < 0.001",
        "body": "Across the three simulation models, growth rate differs significantly — confirms the simulator is sensitive to architecture, not just noise. Cohen's d for the AI-vs-baseline comparison is 1.3, well above the 0.8 threshold.",
    },
    {
        "date": "Mar 03, 2026",
        "title": "First scaffold print succeeded",
        "body": "Ridge thickness within spec, channel widths match the CAD model to ±0.15 mm. Sterilization without warping took two tries — autoclave temp too high on the first attempt.",
    },
    {
        "date": "Mar 12, 2026",
        "title": "Plasmodium took hold",
        "body": "36 hours from transfer to visible growth on the scaffold. Nutrient attractants at target nodes are guiding network formation as predicted. Time-lapse running.",
    },
    {
        "date": "Apr 04, 2026",
        "title": "CV pipeline outputting full network",
        "body": "Adaptive thresholding extracting 214 junctions, 280 edges, 1043 mm total length. Vein clustering shows 96% exploratory tendrils — caught the network mid-transition between exploration and consolidation, which is exactly the behavior Nakagaki described.",
    },
    {
        "date": "Apr 28, 2026",
        "title": "Composite score: 84.1 / 100",
        "body": "All seven criteria cleared their thresholds. Scaffold validated. Writing up.",
    },
]

for e in entries:
    st.markdown(
        f"""
        <div class="timeline-item">
            <span class="step-title">{e['title']}</span>
            <span class="muted" style="margin-left:0.8rem;">{e['date']}</span>
            <p>{e['body']}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

# ---------- Closing ----------
section("Closing Thought")
st.markdown(
    """
    <div class="info-card">
        <p>
            We started this project wanting to prove that AI-designed scaffolds aren't just
            a computational story — that they can be built, grown on, and measured. The
            84.1 / 100 isn't the finish line; it's the proof of concept that lets us move
            on to mammalian cell culture with the simulation-to-validation loop intact.
            The next iteration is the one that actually changes what you can do with
            engineered tissue.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)
