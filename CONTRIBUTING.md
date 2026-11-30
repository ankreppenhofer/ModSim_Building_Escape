# How we work

The repo is our single source of truth. **If it's not in `docs/decisions.md`, it wasn't decided.**
Chat (WhatsApp/Discord/…) is fine for quick talk — but anything that settles something gets written here.

## After a meeting
- One person is note-taker (rotate). They copy [`docs/meetings/_template.md`](docs/meetings/_template.md)
  to `docs/meetings/YYYY-MM-DD-<topic>.md` and push it **the same day**.
- Decisions → also add a row to [`docs/decisions.md`](docs/decisions.md).
- Action items → open a GitHub Issue each (same format as the existing issues), link it in the notes.

## After a supervisor email
- Whoever receives it adds a short dated summary to [`docs/supervisor.md`](docs/supervisor.md)
  (what they said / required / prefer — not the whole thread).
- If it answers something in [`docs/open-questions.md`](docs/open-questions.md), move it to *Answered*.
- If it settles something, add it to `decisions.md` with source "Supervisor email YYYY-MM-DD".

## Code
- Python only. Plots with Python packages, no external UI (fancier visualisation maybe later, if we decide so).
- Work on a branch and open a pull request — no direct commits to `main`.
- Every PR needs approval from a human teammate before merging. **Only Anne merges.**
- Results: raw per-run data and animations go to `output/` (ignored by git). Small final results — summary tables, figures for the report — go to `results/` and are committed. Code + seed must be enough to regenerate `output/`.
- Fill in the *AI use* section of the PR template (needed for the report, #40).
