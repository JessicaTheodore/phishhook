# Learning to Spot the Hook

Adaptive phishing practice game + training dashboard. Quinnipiac CYB 691, Fall 2026. Megan Mohr, Jessica Theodore | Advisor: Frederick Scholl | Client: John Coursen (Fortify Cyber / Edwin)

Players sort practice emails as Phishing or Safe; a dashboard shows weak spots; the adaptive engine picks the next email from the categories the player keeps missing. Compared against random, fixed-difficulty, and an Edwin-style rules baseline using simulated players. Fictional brands, no working links, email only.

## Setup

    python -m venv .venv && source .venv/bin/activate
    pip install -r requirements.txt
    cp .env.example .env        # add ANTHROPIC_API_KEY for LLM generation (optional)
    python -m app.generator     # builds data/email_bank.json (LLM if key set, else templates)
    python -m app.web           # game at http://127.0.0.1:5000, dashboard at /dashboard
    python -m app.simulate      # writes results/simulation.csv + results/simulation_summary.csv
    pytest

## Layout

  * `app/phishscale.py` simplified NIST Phish Scale (documented 1-5 simplification)
  * `app/generator.py` LLM + offline email generation (LLM emails flagged `needs_review` for hand spot-check)
  * `app/engines.py` adaptive / random / fixed / rules engines + two ablation engines
  * `app/simulate.py` simulated players, multi-seed with 95% confidence intervals
  * `app/web.py` Flask game + dashboard + CSV export
  * `tests/test_core.py` unit tests for engines, Phish Scale, adaptive targeting, multi-seed CI

## Simulation modes

| Mode | Description |
|---|---|
| `adaptive` | Targets weak categories, calibrates difficulty (the full adaptive engine) |
| `rules` | Edwin-style baseline: repeat last missed category, fixed mid difficulty |
| `fixed` | Fixed hard difficulty, random category |
| `random` | Random category, random difficulty |
| `adaptive_target_only` | Ablation: targeting only, fixed mid difficulty |
| `adaptive_difficulty_only` | Ablation: adaptive difficulty only, random category |

## Timeline

Dates | Deliverable
---|---
Oct 5-16 | Requirements brief
Oct 19-30 | Game + scored email bank
Nov 2-13 | Working prototype
Nov 16-27 | Results data
Nov 30-Dec 7 | Final report



Quick run command: 

git clone https://github.com/JessicaTheodore/phishhook.git
cd phishhook
python -m venv .venv
source .venv/bin/activate
pip install Flask anthropic pytest
mkdir -p results


python -m app.generator
pytest -v
python -m app.simulate
python -m app.web      # open http://127.0.0.1:5000