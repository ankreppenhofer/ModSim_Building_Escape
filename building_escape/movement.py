"""Movement probabilities: weights of the eight neighbours from the static floor field (issue #8).

For a cell (i, j) and each neighbour offset (a, b) in the Moore neighbourhood:
    P[a, b] = exp(-k * S[i+a, j+b])
Walls (S = inf) and cells outside the map get weight 0. The weights are normalised to probabilities.
The current cell is never a candidate, so an agent always chooses a neighbour to move to.
"""
import numpy as np

# 1 allows diagonal steps between two walls that touch at a corner, 0 forbids them.
CORNER_CUTTING = 0

NEIGHBOUR_OFFSETS = (
    (-1, -1), (-1, 0), (-1, 1),
    (0, -1),           (0, 1),
    (1, -1),  (1, 0),  (1, 1),
)


def movement_probabilities(field, row, col, k):
    """Probability of each of the eight neighbours, in the order of NEIGHBOUR_OFFSETS; sums to 1.

    Raises ValueError if k is not a finite number >= 0, if the position is outside the map,
    if the current cell is a wall or has no reachable exit, or if no neighbour has a finite value.
    """
    if not np.isfinite(k) or k < 0:
        raise ValueError(f"k must be a finite number >= 0, got {k}")
    height, width = field.shape
    if not (0 <= row < height and 0 <= col < width):
        raise ValueError(f"position ({row}, {col}) is outside the map")
    if not np.isfinite(field[row, col]):
        raise ValueError(f"position ({row}, {col}) is a wall or has no reachable exit")
    values = np.full(len(NEIGHBOUR_OFFSETS), np.inf)
    for index, (row_step, col_step) in enumerate(NEIGHBOUR_OFFSETS):
        next_row, next_col = row + row_step, col + col_step
        if 0 <= next_row < height and 0 <= next_col < width:
            if row_step != 0 and col_step != 0 and not CORNER_CUTTING:
                # The two cells the diagonal step passes between must both be open.
                if not (np.isfinite(field[next_row, col]) and np.isfinite(field[row, next_col])):
                    continue
            values[index] = field[next_row, next_col]
    usable = np.isfinite(values)
    if not usable.any():
        raise ValueError(f"cell ({row}, {col}) has no neighbour from which an exit is reachable")
    shifted = values[usable] - values[usable].min()
    weights = np.zeros(len(NEIGHBOUR_OFFSETS))
    weights[usable] = np.exp(-k * shifted)
    return weights / weights.sum()


def choose_target(field, row, col, k, rng):
    """Draw one neighbour with the movement probabilities; returns its (row, col)."""
    probabilities = movement_probabilities(field, row, col, k)
    index = rng.choice(len(NEIGHBOUR_OFFSETS), p=probabilities)
    row_step, col_step = NEIGHBOUR_OFFSETS[index]
    return row + row_step, col + col_step