# Open questions for the supervisor

Collect questions here before a meeting / email. When answered, move them to **Answered**
with date and source, and add a row to [`decisions.md`](decisions.md) if it decides something.

Initial list taken from the "What the spec leaves open" section of
[`documents/Building Escape Guide.html`](../documents/Building%20Escape%20Guide.html).

## Open

### Team decisions (Hannah: "choose what happens")
- [ ] **Blocked occupant:** B targets A's cell (n = 1), but A loses its own conflict and stays. What happens to B?
  Options so far: B is blocked as well (can cascade back through a chain) · B moves and A is displaced · …
- [ ] **Swaps:** A targets B's cell and B targets A's cell — both n = 1. Do they swap?
- [ ] **Cycles:** Three or more agents moving in a ring (A→B→C→A). Allowed?

### Model rules
- [ ] **Diagonal corner-cutting:** Are diagonal moves between two walls touching only at a corner allowed? Same question for the floor-field computation. Current code: allowed, as in the spec (see `decisions.md`, 2026-11-24).
- [ ] **Time step:** How long is one step in seconds, or are results in steps enough? (~0.4 s at 1.3 m/s, but diagonals cover 0.71 m.)

### Tasks / experiments
- [ ] **"Escape-robustness":** Property of the floor plan measured as evacuation time, or stability of that time under changed conditions?
- [ ] **Parameter ranges:** Expected ranges for `k`, `ξ`, crowd size? Any reference result to validate against (e.g. Tanimoto paper)?

### Formal
- [ ] Deadline(s), length and language of the protocol
- [ ] Is code handed in? Final presentation?
- [ ] How far should Task 5 go?

## Answered

- [x] **"Interface file format":** Any documented format (CSV, …) or a specific one? — **Team decision: NumPy `.npz`**, not asked to Hannah (see docs/decisions.md, 2026-11-27)
- [x] **Occupied target cells:** Can an agent target a cell another agent stands on? — **Yes.** The collision rule counts only agents targeting the cell, not the occupant. What happens if the occupant doesn't leave is a team decision (see above). (Hannah, email 2026-11-20)
- [x] **Vacated cells:** Can an agent move into a cell vacated in the same step? — **Yes, no one-step delay.** If A leaves x while B is the only one targeting x, B moves in. (Hannah, email 2026-11-20)
- [x] **"Always wants to move":** confirmed — every agent targets a neighbour cell each step. (Hannah, email 2026-11-20)

<!-- - [x] Question — **Answer** (YYYY-MM-DD, source) -->
