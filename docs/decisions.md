# Decision log

Newest on top. One row per decision. "Source" = meeting note, supervisor email, or PR.
If a decision is reversed, don't delete it — add a new row and mark the old one ~~struck through~~.

| Date | Decision | Why | Who / Source |
|---|---|---|---|
| 2026-12-14 | k = 0 is allowed and gives a uniform random step; negative or non-finite k is rejected | The issue says k is positive, but the guide's slider starts at 0 and describes that case as a random walk | Leslie/Issue #8 |
| 2026-12-14 | Agents are placed only on floor cells with a finite static field value, so an exit is reachable | Spec says "white floor pixel"; the issue requires a reachable exit | Leslie/Issue #7 |
| 2026-12-14 | Zero agents is a valid count | The spec defines N as a natural number and sets no minimum | Leslie/Issue #7 |
| 2026-12-14 | Agents are placed uniformly at random over the eligible cells, without replacement | Spec: "random coordinate" and "spots can only be occupied once" | Leslie/Issue #7 |
| 2026-11-28 | Anyone takes an open task when they have time and assigns themselves to its issues (replaces "tasks are assigned one after another") | So work gets started | Anne |
| 2026-11-27 | Vector field (Task 1, issue #6): uses the assignment differences S[i,j] − S[i−1,j] and S[i,j] − S[i,j−1] with reversed sign (arrows point to the exits); if the cell above/left is a wall (∞), the cell below/right is used instead (S[i+1,j] − S[i,j]); if both are walls, that component is 0 | The assignment does not say how to handle walls; the formula would give ±∞ there. Dropping the component would make arrows along walls point the wrong way, leaving them out would remove arrows in doors | Maxi |
| 2026-11-27 | Precomputed SFFs are stored as NumPy `.npz` files holding the map (`grid`) and the floor field (`field`), via `save_floor_field` / `load_floor_field` in `building_escape/floor_field.py`; files go to `output/floor_fields/` (not committed) | Keeps values and infinite cells exactly and keeps each field together with its floor plan (issue #4); files can be regenerated from the map PNGs | Maxi |
| 2026-11-24 | Static floor field follows the assignment literally: diagonal steps always count, also between two walls touching only at a corner (interim, until the open question on corner-cutting is answered) | The assignment defines the SFF over all 8 neighbours without exceptions; changing it later only affects `shortest_distance_via_neighbours` in `building_escape/floor_field.py` | Maxi |
| 2026-11-24 | All code in the package folder `building_escape/` in the repo root (no `src/`); scripts run from the repo root with `python -m building_escape.<script>` | Imports work without an install step for everyone (IntelliJ, terminal, Codex, Claude); keeps code separate from docs and data | Maxi |
| 2026-11-24 | Raw simulation output (per-run data, animations) stays out of git in `output/`; small final results (summary tables, report figures) are committed in `results/` | Git keeps every file version forever; GitHub rejects files > 100 MB; raw output can be regenerated from code + seed | Maxi |
| 2026-11-24 | AI use is documented per PR in the PR template's *AI use* section | Issue #40 requires disclosure throughout the project | Maxi |
| 2026-11-24 | First draft by 2026-12-11 (soft deadline); then Hannah reviews, meeting the week after | _not recorded_ | Team |
| 2026-11-24 | Maxi organizes the next meeting with Hannah via email | _not recorded_ | Team |
| 2026-11-24 | Python only; plots with Python packages, no external UI (fancier visualisation possibly later) | _not recorded_ | Team |
| 2026-11-24 | Only Anne merges; every PR needs approval from a human teammate | _not recorded_ | Team |
| 2026-11-24 | Maxi starts with Task 1 (maps + static floor field) — milestone [Task 1](https://github.com/ankreppenhofer/ModSim_Building_Escape/milestone/1), issues #1–#6 | _not recorded_ | Team |
| 2026-11-24 | Project context lives in this repo (`docs/`), tasks in GitHub Issues | One place everyone can find and update | Team |
