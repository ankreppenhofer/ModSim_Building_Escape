# ModSim – Building Escape

Group project for *Modelling and Simulation* (TU Wien): an agent-based / cellular-automaton
simulation of a building evacuation, following Tanimoto et al. (2010).
Spec: [`documents/Building Escape.pdf`](documents/Building%20Escape.pdf) ·
Explained guide: [`documents/Building Escape Guide.html`](documents/Building%20Escape%20Guide.html)
(download and open in a browser — GitHub doesn't render HTML).

## Status

| | |
|---|---|
| **Next deadline** | 2026-12-11 — first draft (soft deadline) |
| **Next meeting** | With Hannah, 2026-12-17, 14:00 |
| **Language / tooling** | Python, plots in Python (no external UI) |

_Whoever changes the project state updates this table._

## Team

| Name | GitHub | Focus |
|---|---|---|
| Anne | [@ankreppenhofer](https://github.com/ankreppenhofer) | |
| David | [@DavidGTUW](https://github.com/DavidGTUW) | |
| Leslie | [@LeslieArroyoMendoza](https://github.com/LeslieArroyoMendoza) | |
| Maxi | [@pumbaa-dev](https://github.com/pumbaa-dev) | Task 1 (maps + floor field, #1–#6) |

Supervisor: Hannah (contact via email — see [supervisor log](docs/supervisor.md))

Anyone takes an open task when they have time and assigns themselves to its issues.

## Tasks

The six spec tasks are [milestones](https://github.com/ankreppenhofer/ModSim_Building_Escape/milestones); work items are GitHub Issues within them.

## Setup

```
pip install -r requirements.txt
```

## Where things are

| What | Where |
|---|---|
| Assignment, guide, papers | [`documents/`](documents/) |
| Report (Overleaf project) | [Overleaf](https://www.overleaf.com/project/6afef6940e2975ab43dfb5e2) |
| Code (Python package) | [`building_escape/`](building_escape/) — run scripts from the repo root with `python -m building_escape.<script>` |
| Floor plans (model input) | [`maps/`](maps/) |
| Generated plots, precomputed SFFs (not committed) | `output/` — e.g. `python -m building_escape.plot_floor_field` writes the SFF plots to `output/plots/` |
| Decisions (what, why, who) | [`docs/decisions.md`](docs/decisions.md) |
| Supervisor emails & feedback (summaries) | [`docs/supervisor.md`](docs/supervisor.md) |
| Questions for the supervisor | [`docs/open-questions.md`](docs/open-questions.md) |
| Meeting notes | [`docs/meetings/`](docs/meetings/) |
| How we work together | [`CONTRIBUTING.md`](CONTRIBUTING.md) |
| Context for AI agents (Codex, Claude, …) | [`AGENTS.md`](AGENTS.md) |
| Tasks / to-dos | [Milestones](https://github.com/ankreppenhofer/ModSim_Building_Escape/milestones) + Issues |
