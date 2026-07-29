# Research Portfolio Completion Plan

Updated: 2026-07-29

## Milestone 0 — Safety and intent

### RP-001 — Reconcile repository and audit scope

* Reason: preserve the clean baseline and define evidence-backed completion.
* Files: repository metadata, all Python entrypoints, README, assets.
* Dependencies: none.
* Acceptance: project purpose, architecture, optional assets, and working-tree
  ownership are documented.
* Verification: `git status -sb`; source/README review.
* Status: COMPLETED
* Commit: `05b2166`

## Milestone 1 — Runtime compatibility

### RP-002 — Replace removed Streamlit width API

* Reason: 15 current calls emit removal warnings after the documented
  2025-12-31 cutoff.
* Files: `Dashboard.py`, Timeline, Results, and Poster pages.
* Dependencies: RP-001.
* Acceptance: all calls use `width="stretch"` and no entrypoint contains
  `use_container_width=`.
* Verification: `python3 -m unittest discover -s tests -v`.
* Status: COMPLETED
* Commit: `05b2166`

### RP-003 — Add full entrypoint smoke coverage

* Reason: one broken page should fail verification even when the landing page
  still starts.
* Files: `tests/test_app.py`.
* Dependencies: RP-002.
* Acceptance: the dashboard and seven pages render through Streamlit's testing
  API without exceptions.
* Verification: `python3 -m unittest discover -s tests -v`.
* Status: COMPLETED
* Commit: `05b2166`

### RP-004 — Add CI parity

* Reason: keep the supported runtime path healthy after future changes.
* Files: `.github/workflows/verify.yml`.
* Dependencies: RP-003.
* Acceptance: CI installs `requirements.txt` and runs the same local suite on
  pushes and pull requests.
* Verification: workflow/source comparison.
* Status: COMPLETED
* Commit: `05b2166`

## Milestone 2 — Documentation and release

### RP-005 — Complete operational documentation

* Reason: setup, private deployment, verification, optional assets, and
  limitations must match the code.
* Files: `README.md`, `docs/PROJECT_AUDIT.md`,
  `docs/COMPLETION_PLAN.md`, `docs/FINAL_STATUS.md`.
* Dependencies: RP-002 through RP-004.
* Acceptance: documented commands are exercised and limitations are explicit.
* Verification: manual command/document comparison.
* Status: COMPLETED
* Commit: `05b2166` plus the final handoff documentation commit.

### RP-006 — Commit and synchronize the verified branch

* Reason: preserve and share the completed project state.
* Files: Git metadata only.
* Dependencies: RP-005.
* Acceptance: clean `main` matches `origin/main`.
* Verification: `git status -sb`; `git rev-parse main origin/main`.
* Status: COMPLETED
* Commit: `502bdce` plus the GitHub-sync status documentation commit.
* Result: remote fetch and push succeeded after one transient DNS failure.
