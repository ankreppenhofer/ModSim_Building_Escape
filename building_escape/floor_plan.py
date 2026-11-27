"""Floor plans: cell types, loading and saving map PNGs, and checking that exits are reachable.

Each pixel of a map PNG is one 0.5 m x 0.5 m cell:
    white (255, 255, 255) = floor
    black (0, 0, 0)       = wall / obstacle
    red   (255, 0, 0)     = exit
"""
from collections import deque   # queue for the reachability check (breadth-first search)

import numpy as np              # the map is stored as a 2D numpy matrix
from PIL import Image           # Pillow: reading and writing PNG files

FLOOR, WALL, EXIT = 0, 1, 2     # cell types, used as values in the map matrix
COLORS = {FLOOR: (255, 255, 255), WALL: (0, 0, 0), EXIT: (255, 0, 0)}  # exact PNG colours per cell type
CELL_SIZE_M = 0.5               # edge length of one cell (= one pixel) in metres


def save_map_as_png(grid, path):
    """Write the map matrix as a PNG image using the colours in COLORS."""
    height, width = grid.shape
    image = np.zeros((height, width, 3), dtype=np.uint8)  # one RGB value (3 numbers) per cell
    for cell_type, color in COLORS.items():
        image[grid == cell_type] = color                  # colour all cells of this type
    Image.fromarray(image, mode="RGB").save(path)


def load_map_from_png(path):
    """Read a PNG and turn it back into a map matrix; fails on any colour not in COLORS or if there is no exit."""
    image = np.asarray(Image.open(path).convert("RGB"))  # height x width x 3 matrix of RGB values
    height, width, _ = image.shape
    unknown = 255                                         # placeholder for pixels that match no colour
    grid = np.full((height, width), unknown, dtype=np.uint8)
    for cell_type, color in COLORS.items():
        matches = np.all(image == color, axis=-1)         # True/False matrix: True where all 3 RGB values match this colour
        grid[matches] = cell_type
    unknown_count = int((grid == unknown).sum())
    if unknown_count > 0:
        raise ValueError(f"{path.name}: {unknown_count} pixels are not floor/wall/exit colours")
    if not (grid == EXIT).any():                          # a map needs at least one exit
        raise ValueError(f"{path.name}: the map has no exit (no red pixels)")
    return grid


def count_unreachable_floor_cells(grid):
    """Check that every floor cell has a path to an exit.

    Starting at the exits, spread to neighbouring floor cells layer by layer
    (breadth-first search) and count the floor cells never reached. Valid map: 0.
    """
    # only straight moves: diagonal corner-cutting is still an open question, see docs/open-questions.md
    height, width = grid.shape
    reached = grid == EXIT                                  # True/False matrix: cells reached so far
    queue = deque((row, col) for row, col in np.argwhere(reached))  # start with all exit cells
    while queue:
        row, col = queue.popleft()                          # next cell, in order of distance to the exit
        for row_step, col_step in ((1, 0), (-1, 0), (0, 1), (0, -1)):  # down, up, right, left
            next_row, next_col = row + row_step, col + col_step
            inside_map = 0 <= next_row < height and 0 <= next_col < width
            if inside_map and grid[next_row, next_col] == FLOOR and not reached[next_row, next_col]:
                reached[next_row, next_col] = True
                queue.append((next_row, next_col))          # its neighbours are checked later
    unreachable = (grid == FLOOR) & ~reached                # True/False matrix: floor that was never reached
    return int(unreachable.sum())
