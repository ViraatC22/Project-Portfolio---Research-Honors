# Digital Portfolio — GSEF 2026

A Streamlit-based digital portfolio for the GSEF 2026 project **"Neural Network Based 3D Scaffolds for Organoid Growth Informed by CNN-Based Biological Network Analysis"** by Viraat Chauhan, Shaun Iyer, and Suryansh Sahitya.

## Run locally

```bash
pip install -r requirements.txt
streamlit run Dashboard.py
```

Then open [http://localhost:8501](http://localhost:8501).

## Structure

- `Dashboard.py` — landing page with the bold hero, headline results, and category navigation
- `styles.py` — shared design system (colors, components, helper functions)
- `pages/` — the seven tabs Streamlit picks up automatically:
  - `1_👥_About_Us.py` — **Personal**
  - `2_🔬_Methodology.py` — **Process**
  - `3_📅_Timeline.py` — **Process**
  - `4_📊_Results.py` — **Product** (interactive Plotly dashboard)
  - `5_📌_Poster.py` — **Product** (poster preview + PDF download)
  - `6_📚_Literature.py` — **Perspective**
  - `7_💭_Reflection.py` — **Perspective**
- `assets/` — drop the source poster here:
  - `assets/GSEF_Poster_2026.pdf` — enables the download button
  - `assets/images/poster_page1_web.png` — rendered preview of poster page 1 (1200 px wide)
  - `assets/images/poster_page2_web.png` — rendered preview of poster page 2 (1200 px wide)

The Poster page falls back to a text outline if the images aren't present, so the site works even without the assets.

## Rubric coverage

| Requirement | Points | Where |
|---|---|---|
| Home page with bold graphic/title | 10 | `Dashboard.py` hero block |
| Overall visual / professional presentation | 10 | `styles.py` design system |
| Six or more tabs completed | 60 | 7 pages in `pages/` |
| Tabs cover all 4 categories | 20 | Personal · Process · Product · Perspective (mapped above) |

## Deploy

Push to a public GitHub repo, then on [streamlit.io/cloud](https://streamlit.io/cloud) create a new app pointing at `Dashboard.py`. Free public URL, no extra config required.
# Project-Portfolio---Research-Honors
