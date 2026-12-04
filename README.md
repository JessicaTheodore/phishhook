# Learning to Spot the Hook

Adaptive phishing practice game + training dashboard. Quinnipiac CYB 691, Fall 2026.
Megan Mohr, Jessica Theodore | Advisor: Frederick Scholl | Client: John Coursen (Fortify Cyber / Edwin)

Players sort practice emails as Phishing or Safe; a dashboard shows weak spots; the adaptive engine picks the next email from the categories the player keeps missing. Compared against random, fixed-difficulty, an Edwin-style rules baseline, two ablation engines, and a UCB1 bandit, using simulated players. Fictional brands, no working links, email only.

## Setup

**Windows (PowerShell):**

    cd C:\Users\jessi\Downloads\phishhook\phishhook
    python -m venv .venv
    .\.venv\Scripts\Activate.ps1
    pip install -r requirements.txt
    Copy-Item .env.example .env        # optional: add ANTHROPIC_API_KEY for LLM generation

**macOS / Linux:**

    python -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    cp .env.example .env               # optional: add ANTHROPIC_API_KEY for LLM generation

## Quick run (one command)

From the repo root, with the venv active:

    python run_all.py

This builds the email bank if missing, calibrates parameters, runs the multi-seed simulation, and launches the web app. Output CSVs land in `results/`.

Useful flags:

    python run_all.py --no-web           # run everything except the web app
    python run_all.py --skip-calibrate   # skip calibration (use current lr/penalty)

## Manual pipeline (step by step)

    python -m app.generator    # builds data/email_bank.json
    python -m app.calibrate    # prints calibrated lr/penalty; export as PHISHHOOK_LR / PHISHHOOK_PENALTY
    python -m app.simulate     # writes 4 CSVs to results/
    python -m app.web          # game at http://127.0.0.1:5000, dashboard at /dashboard
    pytest -v                  # run tests

## Layout

  * `app/phishscale.py` simplified NIST Phish Scale (1-5 simplification)
  * `app/generator.py` LLM + offline email generation (`needs_review` flag)
  * `app/engines.py` random / fixed / rules / adaptive / 2 ablations / bandit
  * `app/simulate.py` multi-seed simulation with 95% CIs, per-category, learning curves
  * `app/calibrate.py` grid-search to match Ho et al. (2025) improvement target
  * `app/store.py` SQLite persistence (session survives restart)
  * `app/player.py` recency-weighted miss rate + response time + confidence
  * `app/web.py` Flask game + dashboard + CSV export
  * `run_all.py` one-shot pipeline runner
  * `tests/test_core.py` unit tests

## Simulation outputs (results/)

| File | Contents |
|---|---|
| `simulation_summary.csv` | one row per engine: mean weakest-category skill, 95% CI, n |
| `simulation_per_category.csv` | mean final skill per category per engine, with CI |
| `learning_curves.csv` | mean weakest-category skill per round, with CI |
| `simulation.csv` | full long format (one row per engine/seed/player/round) |

## Simulation modes

| Mode | Description |
|---|---|
| `adaptive` | Targets weak categories + calibrates difficulty (the full engine) |
| `rules` | Repeats last missed category, fixed mid difficulty |
| `fixed` | Fixed hard difficulty, random category |
| `random` | Random category, random difficulty |
| `adaptive_target_only` | Ablation: targeting only |
| `adaptive_difficulty_only` | Ablation: adaptive difficulty only |
| `bandit` | UCB1 over categories: explores under-practiced, exploits high-miss |

## Timeline

Dates | Deliverable
---|---
Oct 5-16 | Requirements brief
Oct 19-30 | Game + scored email bank
Nov 2-13 | Working prototype
Nov 16-27 | Results data
Nov 30-Dec 7 | Final report, demo (IRB approval first for any classmate test)