"""Generate the fictional floor plans for Task 1 (issue #1).

Run from the repo root:  python -m building_escape.generate_maps
The PNGs are written to maps/ and validated after writing.
"""
from pathlib import Path        # file paths that work on Windows, macOS and Linux

import numpy as np              # the map is stored as a 2D numpy matrix

from building_escape.floor_plan import (
    CELL_SIZE_M, EXIT, FLOOR, WALL,
    count_unreachable_floor_cells, load_map_from_png, save_map_as_png,
)

OUT_DIR = Path(__file__).parent.parent / "maps"  # repo_root/maps, wherever the script is run from


# --- drawing helpers (all positions and sizes in pixels) ---

def create_outer_floor_wall(width, height):
    """Floor surrounded by a 1-cell outer wall."""
    grid = np.full((height, width), FLOOR, dtype=np.uint8)       # numpy order: rows (height) first, then columns
    grid[0, :] = WALL                                            # top border: first row, all columns
    grid[-1, :] = WALL                                           # bottom border: last row, all columns
    grid[:, 0] = WALL                                            # left border: all rows, first column
    grid[:, -1] = WALL                                           # right border: all rows, last column
    return grid


def fill_rectangle(grid, row, col, height, width, value):
    """Set a rectangle to one cell type; (row, col) is its top-left cell."""
    # every map element is a rectangle; one cell = 1 x 1 rectangle
    grid[row:row + height, col:col + width] = value  # all cells from (row, col) to (row+height-1, col+width-1)


def build_map(width, height, interior_walls, obstacles, doors, exits):
    """Build a map from its description; each element is a rectangle (row, col, height, width)."""
    grid = create_outer_floor_wall(width=width, height=height)
    for rect in interior_walls:
        fill_rectangle(grid, **rect, value=WALL)   # walls inside the building
    for rect in obstacles:
        fill_rectangle(grid, **rect, value=WALL)   # furniture, pillars, ...: same cell type as walls
    for rect in doors:
        fill_rectangle(grid, **rect, value=FLOOR)  # drawn after walls: cuts an opening into a wall
    for rect in exits:
        fill_rectangle(grid, **rect, value=EXIT)   # drawn last: replaces part of the outer wall
    return grid


# --- maps ---

MAPS = {  # map name -> description; add new maps here, no code changes needed
    "01_single_room": {
        "width": 40, "height": 30,  # 20 x 15 m
        "interior_walls": [],
        "obstacles": [],
        "doors": [],
        "exits": [
            {"row": 14, "col": 39, "height": 2, "width": 1},  # 1 m exit, centred in the right wall
        ],
    },
    "02_two_exits": {
        "width": 40, "height": 30,  # 20 x 15 m
        "interior_walls": [],
        "obstacles": [],
        "doors": [],
        "exits": [
            {"row": 14, "col": 0, "height": 2, "width": 1},   # 1 m exit, centred in the left wall
            {"row": 14, "col": 39, "height": 2, "width": 1},  # 1 m exit, centred in the right wall
        ],
    },
    "03_two_rooms": {
        "width": 40, "height": 30,  # 20 x 15 m
        "interior_walls": [
            {"row": 1, "col": 19, "height": 28, "width": 1},  # vertical wall in the middle, top to bottom
        ],
        "obstacles": [],
        "doors": [
            {"row": 14, "col": 19, "height": 2, "width": 1},  # 1 m door, centred in the middle wall
        ],
        "exits": [
            {"row": 14, "col": 39, "height": 2, "width": 1},  # 1 m exit, centred in the right wall
        ],
    },
}


def check_saved_map(grid, path):
    """Read the PNG back and stop with an error if it differs from the map or has unreachable floor."""
    loaded_grid = load_map_from_png(path)                  # read the PNG back to check what was written
    if not np.array_equal(loaded_grid, grid):
        raise ValueError(f"{path.name}: the saved PNG differs from the built map")
    unreachable_count = count_unreachable_floor_cells(loaded_grid)
    if unreachable_count > 0:
        raise ValueError(f"{path.name}: {unreachable_count} floor cells cannot reach an exit")


def print_map_summary(name, grid, path):
    """Print size and cell counts of a map, and ask the user to look at the PNG."""
    height, width = grid.shape
    floor_count = int((grid == FLOOR).sum())
    exit_count = int((grid == EXIT).sum())
    print(f"{name}: {width}x{height} px = {width * CELL_SIZE_M} x {height * CELL_SIZE_M} m, "
          f"{floor_count} floor cells, {exit_count} exit cells")
    print(f"  -> saved {path}")                           # full path, clickable in the IntelliJ console
    print("     please open the PNG and check the map visually")


def main():
    """Build, save, check and summarise every map in MAPS."""
    for name, description in MAPS.items():
        grid = build_map(**description)
        path = OUT_DIR / f"{name}.png"
        save_map_as_png(grid, path)
        check_saved_map(grid, path)
        print_map_summary(name, grid, path)


if __name__ == "__main__":
    main()
