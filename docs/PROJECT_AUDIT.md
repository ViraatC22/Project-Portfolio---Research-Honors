# Research Portfolio Project Audit

Audit date: 2026-07-29

## 1. Project purpose

This repository is a rubric-oriented Streamlit portfolio for a GSEF 2026
research project on neural-network-designed scaffolds and biological-network
analysis. The README, page names, dashboard narrative, timeline, poster outline,
and reflection consistently support that intent.

## 2. Existing architecture

`Dashboard.py` is the landing page. Seven modules in `pages/` provide Personal,
Process, Product, and Perspective sections. `styles.py` owns the shared CSS and
Plotly styling helpers. Research metrics are embedded in the presentation
modules as Pandas data frames and constants. Optional poster assets live under
`assets/`; the Poster page has a text fallback when they are absent.

## 3. Current functionality

* Data-forward dashboard with KPI, radar, bar, and network-analysis charts.
* Seven rubric-mapped supporting pages.
* Shared visual design system.
* Optional poster preview and PDF download with a non-breaking fallback.
* Read-only local operation with no credentials or external services.

## 4. Broken functionality

The application used `use_container_width=True` in 15 Streamlit calls. The
installed runtime reports that this argument was removed after 2025-12-31 and
directs callers to `width="stretch"`. Every page therefore emitted compatibility
warnings in the current 2026 environment and was exposed to a future runtime
failure.

All 15 calls now use the supported width API.

## 5. Missing functionality

The project originally had no automated validation despite having eight
separate entrypoints. It now has render smoke coverage for all eight. No
repository evidence requires data entry, authentication, persistence, or a
backend.

The poster PDF/images are absent, but the source explicitly defines them as
optional and implements a complete fallback. They are therefore not a
completion blocker.

## 6. Build and runtime problems

Dependency imports, syntax compilation, all entrypoint render tests, Streamlit
startup, and the health endpoint pass. The repository specifies compatible
minimum dependency versions rather than a lockfile, so future dependency drift
remains possible.

## 7. Dependency problems

The project uses only Streamlit, Plotly, and Pandas. All declared packages import
in the current environment. A project-specific lock policy was not present, so
the recovery did not introduce an arbitrary competing lock format.

## 8. Security concerns

No hard-coded credential, external API client, upload surface, database, or
personal-data collection was found. The HTML passed to Streamlit is
repository-authored presentation content. Working-tree and staged secret-pattern
scans completed without a match before the implementation commit.

## 9. Testing gaps

Previously there were no tests. `tests/test_app.py` now checks:

1. the expected dashboard plus seven pages exist;
2. every entrypoint renders without a Streamlit exception; and
3. the removed container-width argument is not reintroduced.

## 10. Documentation gaps

The original README had only minimal setup and instructed the owner to publish a
public repository. It now documents a virtual environment, the verification
command, CI, architecture additions, optional assets, limitations, privacy, and
private-repository deployment.

## 11. Deployment gaps

The app is compatible with Streamlit hosting and needs no secrets. No deployment
workflow was inferred. The README now explains how to grant Streamlit access to
a private repository instead of making public visibility the default.

## 12. Accessibility and usability gaps

Charts have titles, legends, and numeric alternatives; page content is
structured with headings. Full keyboard, contrast, and screen-reader automation
is not present. Optional poster images should receive descriptive alt text if
they are added later.

## 13. Completion definition

The supported portfolio scope is complete when all eight entrypoints render
without exceptions on the declared dependencies, deprecated runtime APIs are
removed, verification runs locally and in CI, optional assets degrade
gracefully, setup/deployment instructions are accurate, and the verified branch
is pushed.

## 14. Prioritized implementation plan

1. Replace the removed Streamlit width API.
2. Add render-level coverage for every entrypoint.
3. Add minimal CI using the documented local command.
4. Synchronize setup, deployment, limitations, and security documentation.
5. Perform syntax, test, startup, diff, and secret checks.
6. Commit and push the verified milestone.

## 15. Known blockers and assumptions

The displayed research measurements are treated as approved presentation
content because the repository does not include the raw experimental dataset or
analysis pipeline. This recovery verifies the software representation, not the
scientific derivation of those numbers.

The first remote fetch attempt failed because DNS could not resolve
`github.com`. A retry succeeded, and the completed branch was pushed.
