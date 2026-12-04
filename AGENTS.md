# Context for AI coding agents (Codex, Claude Code, Copilot, Cursor, …)

Group project (4 students, TU Wien *Modelling and Simulation*): simulate a building evacuation
with a cellular-automaton / agent-based model after Tanimoto et al. (2010).

Read before working:
- `documents/Building Escape.pdf` — the assignment (authoritative)
- `docs/decisions.md` — what the team has decided; don't contradict it silently
- `docs/open-questions.md` — points not yet settled; flag when code depends on one of them
- `docs/supervisor.md` — supervisor feedback, newest on top

Conventions: see `CONTRIBUTING.md`. In short: Python only, plots via Python packages, no external UI.
All code lives in the package `building_escape/`; run scripts from the repo root with `python -m building_escape.<script>`.
Write raw simulation output to `output/` (git-ignored); only small final results go to `results/`.
Work on branches, never commit to `main`, never merge — PRs need human approval and only Anne merges.
When an assumption fills a gap in the spec, say so and suggest logging it in `docs/decisions.md`.
