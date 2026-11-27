# Floor plans

Fictional floor plans used as model input (Task 1, issue #1).

**Scale: 1 pixel = 1 cell = 0.5 m × 0.5 m.** A 1 m door is 2 px wide.

| Colour | RGB | Meaning |
|---|---|---|
| White | `255, 255, 255` | Floor |
| Black | `0, 0, 0` | Wall / obstacle |
| Red | `255, 0, 0` | Exit |

No other colours, no anti-aliasing. The maps are generated, not drawn by hand.

**Add or change a map:** edit its entry in `MAPS` in [`building_escape/generate_maps.py`](../building_escape/generate_maps.py). Every element
(interior wall, obstacle, door, exit) is a rectangle given by `row, col, height, width` in pixels.
Then run `python -m building_escape.generate_maps` from the repo root.

The script checks that every PNG contains only these three colours and that every floor
cell can reach an exit using straight moves only (valid whatever we decide about diagonal
corner-cutting).

| Map | Size | What it tests |
|---|---|---|
| `01_single_room` | 40×30 px = 20×15 m | Open room, one 1 m exit — the simplest bottleneck |
| `02_two_exits` | 40×30 px = 20×15 m | Same room, a second 1 m exit in the opposite wall |
| `03_two_rooms` | 40×30 px = 20×15 m | Same room split by a wall with a 1 m door; only the right room has an exit |
