"""Static floor field (SFF): walking distance in metres from every cell to the nearest exit (issue #3).

Also: saving/loading as .npz (issue #4).
"""
import math                     # sqrt for the diagonal step length

import numpy as np              # the floor field is a 2D numpy matrix, same shape as the map

from building_escape.floor_plan import CELL_SIZE_M, EXIT, FLOOR

STRAIGHT_STEP_M = CELL_SIZE_M                 # distance between centres of side-by-side cells: 0.5 m
DIAGONAL_STEP_M = CELL_SIZE_M * math.sqrt(2)  # distance between centres of diagonal cells: ~0.707 m

STRAIGHT_NEIGHBOURS = ((1, 0), (-1, 0), (0, 1), (0, -1))    # (row_step, col_step): down, up, right, left
DIAGONAL_NEIGHBOURS = ((1, 1), (1, -1), (-1, 1), (-1, -1))  # down-right, down-left, up-right, up-left


def compute_static_floor_field(grid):
    """Return a matrix with the walking distance (m) to the nearest exit for every cell.

    Exits are 0, walls and unreachable floor stay infinite. Follows the assignment:
    repeat passes over all floor cells, update all cells at once, stop when nothing changes.
    """
    # diagonal steps always count, also between two walls touching at a corner (as in the assignment);
    # whether to forbid that is still an open question, see docs/open-questions.md
    field = np.full(grid.shape, np.inf)       # every cell starts at infinity
    field[grid == EXIT] = 0.0                 # exits are 0 m away from an exit

    changed = True
    while changed:                            # one pass per loop; stop when a pass changes nothing
        changed = False
        new_field = field.copy()              # write into a copy: all cells are updated at once
        for row, col in np.argwhere(grid == FLOOR):
            candidate = shortest_distance_via_neighbours(field, row, col)
            if candidate < field[row, col]:
                new_field[row, col] = candidate
                changed = True
        field = new_field
    return field


def shortest_distance_via_neighbours(field, row, col):
    """Smallest neighbour value plus the step length to it (infinite if no neighbour is reached yet)."""
    best = np.inf
    for row_step, col_step in STRAIGHT_NEIGHBOURS:
        best = min(best, neighbour_value(field, row + row_step, col + col_step) + STRAIGHT_STEP_M)
    for row_step, col_step in DIAGONAL_NEIGHBOURS:
        best = min(best, neighbour_value(field, row + row_step, col + col_step) + DIAGONAL_STEP_M)
    return best


def neighbour_value(field, row, col):
    """Field value of a cell, or infinity if the cell is outside the map."""
    height, width = field.shape
    inside_map = 0 <= row < height and 0 <= col < width  # True if row is 0..height-1 and col is 0..width-1
    return field[row, col] if inside_map else np.inf


def save_floor_field(path, grid, field):
    """Write the map matrix and its floor field into one .npz file (NumPy archive)."""
    np.savez(path, grid=grid, field=field)        # stored under the names "grid" and "field"; inf is kept exactly


def load_floor_field(path):
    """Read a .npz file written by save_floor_field; returns (grid, field)."""
    with np.load(path) as archive:                # closes the file again after reading
        return archive["grid"], archive["field"]
