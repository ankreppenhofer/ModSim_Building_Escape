"""Agents: one person per walkable cell, placed at random with a seed (issue #7).

An agent is a floor cell that is walkable (FLOOR) and from which an exit is reachable (finite field value).
Run from the repo root:  python -m building_escape.agents --map 03_two_rooms --agents 20 --seed 1
"""
import argparse
from dataclasses import dataclass
from pathlib import Path

import numpy as np

from building_escape.floor_field import compute_static_floor_field
from building_escape.floor_plan import FLOOR, load_map_from_png

MAPS_DIR = Path(__file__).parent.parent / "maps"


@dataclass
class Agent:
    """One person: a fixed ID and the cell (row, col) it currently occupies."""
    agent_id: int
    row: int
    col: int


def walkable_cells(grid, field):
    """All (row, col) pairs where an agent may stand: floor cells with a finite field value.

    A finite value means an exit is reachable from that cell. Exits and walls are never included.
    """
    if grid.shape != field.shape:
        raise ValueError(f"map shape {grid.shape} and field shape {field.shape} differ")
    return np.argwhere((grid == FLOOR) & np.isfinite(field))


def place_agents(grid, field, n_agents, seed=None):
    """Place n_agents on distinct random walkable cells; the same seed always gives the same placement.

    Raises TypeError if n_agents is not an integer, and ValueError if it is negative or larger than
    the number of walkable cells (no cell may hold two agents).
    """
    if isinstance(n_agents, bool) or not isinstance(n_agents, (int, np.integer)):
        raise TypeError(f"n_agents must be an integer, got {type(n_agents).__name__}")
    cells = walkable_cells(grid, field)
    if n_agents < 0:
        raise ValueError(f"n_agents must not be negative, got {n_agents}")
    if n_agents > len(cells):
        raise ValueError(f"n_agents={n_agents} exceeds the {len(cells)} walkable cells with a reachable exit")
    rng = np.random.default_rng(seed)
    chosen = rng.choice(len(cells), size=n_agents, replace=False)
    return [Agent(agent_id=i, row=int(cells[c, 0]), col=int(cells[c, 1])) for i, c in enumerate(chosen)]


def main():
    """Load a map from maps/, place the agents and print their cells."""
    parser = argparse.ArgumentParser(description="Place agents on a floor plan.")
    parser.add_argument("--map", required=True, help="map name without .png, e.g. 03_two_rooms")
    parser.add_argument("--agents", type=int, required=True, help="number of agents (0 or more)")
    parser.add_argument("--seed", type=int, default=None, help="random seed; same seed, same placement")
    args = parser.parse_args()
    grid = load_map_from_png(MAPS_DIR / f"{args.map}.png")
    field = compute_static_floor_field(grid)
    agents = place_agents(grid, field, args.agents, seed=args.seed)
    print(f"{args.map}: placed {len(agents)} agents on {len(walkable_cells(grid, field))} walkable cells (seed={args.seed})")
    for agent in agents:
        print(f"  agent {agent.agent_id}: row {agent.row}, col {agent.col}")


if __name__ == "__main__":
    main()
