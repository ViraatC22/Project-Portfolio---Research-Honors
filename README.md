# Digital Portfolio — GSEF 2026

A Streamlit-based digital portfolio for the GSEF 2026 project **"Neural Network Based 3D Scaffolds for Organoid Growth Informed by CNN-Based Biological Network Analysis"** by Viraat Chauhan, Shaun Iyer, and Suryansh Sahitya.

## Status

All eight Streamlit entrypoints pass automated render smoke tests. The dashboard
also uses the current Streamlit width API and has a CI workflow that repeats the
same test suite on pushes and pull requests.

## Run locally

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 -m streamlit run Dashboard.py
```

Then open [http://localhost:8501](http://localhost:8501).

## Verify

```bash
python3 -m unittest discover -s tests -v
```

The suite renders the dashboard and every page through Streamlit's testing API,
checks for runtime exceptions, confirms all eight expected entrypoints exist,
and prevents reintroduction of the removed `use_container_width` API.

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
- `tests/` — render-level smoke tests for every Streamlit entrypoint
- `.github/workflows/verify.yml` — CI parity with the local verification command
- `docs/` — project audit, completion plan, and final status

## Rubric coverage

| Requirement | Points | Where |
|---|---|---|
| Home page with bold graphic/title | 10 | `Dashboard.py` hero block |
| Overall visual / professional presentation | 10 | `styles.py` design system |
| Six or more tabs completed | 60 | 7 pages in `pages/` |
| Tabs cover all 4 categories | 20 | Personal · Process · Product · Perspective (mapped above) |

## Deploy

Keep the GitHub repository private unless a project owner explicitly chooses
otherwise. In [Streamlit Community Cloud](https://streamlit.io/cloud), authorize
access to the private repository and create an app pointing at `Dashboard.py`.
No environment variables or secrets are required.

## Known limitations

- Poster images and the PDF are optional local assets and are not currently
  versioned; the Poster page deliberately falls back to a complete text outline.
- Research metrics are presentation data embedded in the page modules rather
  than loaded from a reproducible analysis export.
- CI verifies rendering and compatibility, not the scientific calculations that
  produced the displayed research results.

## Security and privacy

The portfolio is read-only. It has no authentication, uploads, persistent
storage, external API calls, or required secrets.

## Troubleshooting

- If a chart fails to render, recreate the virtual environment and reinstall
  `requirements.txt`.
- If the poster download or preview is missing, confirm the optional filenames
  under `assets/` exactly match those listed in the Structure section.
- Run the verification command before treating an individual page failure as a
  browser-only problem.

## Repository and license

GitHub: `https://github.com/ViraatC22/Project-Portfolio---Research-Honors`

No license file is currently included. Unless the repository owner adds one,
normal copyright restrictions apply.

## Project records

- `docs/PROJECT_AUDIT.md`
- `docs/COMPLETION_PLAN.md`
- `docs/FINAL_STATUS.md`
