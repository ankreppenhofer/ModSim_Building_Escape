"""Heatmaps of the static floor field (issue #5) and arrow plots of the vector field (issue #6) for every map.

Run from the repo root:  python -m building_escape.plot_floor_field
The plots are written to output/plots/.
"""
from pathlib import Path        # file paths that work on Windows, macOS and Linux

import matplotlib
matplotlib.use("Agg")           # write image files only, no window
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import ListedColormap

from building_escape.floor_field import compute_exit_directions, compute_static_floor_field
from building_escape.floor_plan import CELL_SIZE_M, EXIT, FLOOR, WALL, load_map_from_png

MAPS_DIR = Path(__file__).parent.parent / "maps"             # repo_root/maps
OUT_DIR = Path(__file__).parent.parent / "output" / "plots"  # repo_root/output/plots (not committed)


def draw_walls_and_exits(ax, grid, extent):
    """Draw walls black and exits red; floor cells stay transparent."""
    ax.imshow(np.ma.masked_where(grid != WALL, grid), cmap=ListedColormap(["black"]), extent=extent)  # masked = not drawn
    ax.imshow(np.ma.masked_where(grid != EXIT, grid), cmap=ListedColormap(["red"]), extent=extent)


def plot_floor_field_heatmap(grid, field, title, path):
    """Save a heatmap of the SFF: floor coloured by distance to the exit, walls black, exits red."""
    height, width = grid.shape
    extent = (0, width * CELL_SIZE_M, height * CELL_SIZE_M, 0)  # axes in metres, row 0 at the top like the PNG
    fig, ax = plt.subplots(figsize=(8, 6))
    unreachable = (grid == FLOOR) & ~np.isfinite(field)
    floor_field = np.ma.masked_where((grid != FLOOR) | unreachable, field)
    image = ax.imshow(floor_field, cmap="viridis", extent=extent)
    ax.imshow(np.ma.masked_where(~unreachable, unreachable), cmap=ListedColormap(["lightgrey"]), extent=extent)
    draw_walls_and_exits(ax, grid, extent)
    fig.colorbar(image, ax=ax, label="walking distance to the nearest exit [m]")
    ax.set_xlabel("x [m]")
    ax.set_ylabel("y [m]")
    ax.set_title(f"Static floor field: {title}  (black = wall, red = exit)")
    fig.savefig(path, dpi=120, bbox_inches="tight")
    plt.close(fig)


def plot_exit_directions(grid, down, right, title, path):
    """Save an arrow plot of the vector field towards the exits (issue #6) on top of the floor plan and the cell grid."""
    height, width = grid.shape
    extent = (0, width * CELL_SIZE_M, height * CELL_SIZE_M, 0)  # axes in metres, row 0 at the top like the PNG
    rows, cols = np.indices(grid.shape)                     # row and column number of every cell
    x = (cols + 0.5) * CELL_SIZE_M                          # cell centres in metres
    y = (rows + 0.5) * CELL_SIZE_M
    fig, ax = plt.subplots(figsize=(10, 7.5))
    draw_walls_and_exits(ax, grid, extent)
    ax.set_xticks(np.arange(0, width * CELL_SIZE_M, CELL_SIZE_M), minor=True)   # one grid line per cell edge
    ax.set_yticks(np.arange(0, height * CELL_SIZE_M, CELL_SIZE_M), minor=True)
    ax.grid(which="minor", color="lightgrey", linewidth=0.5)
    ax.quiver(x, y, right, down, angles="xy", scale_units="xy", scale=1.6, pivot="middle")  # scale 1.6: longest arrow (0.71) fits in one cell; NaN = no arrow
    ax.set_xlabel("x [m]")
    ax.set_ylabel("y [m]")
    ax.set_title(f"Vector field towards the exits: {title}  (black = wall, red = exit)")
    fig.savefig(path, dpi=120, bbox_inches="tight")
    plt.close(fig)


def main():
    """Plot the SFF heatmap and the vector field of every map PNG in maps/."""
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for map_path in sorted(MAPS_DIR.glob("*.png")):
        grid = load_map_from_png(map_path)
        field = compute_static_floor_field(grid)
        path = OUT_DIR / f"{map_path.stem}_sff.png"
        plot_floor_field_heatmap(grid, field, map_path.stem, path)
        print(f"  -> saved {path}")
        down, right = compute_exit_directions(grid, field)
        path = OUT_DIR / f"{map_path.stem}_vectors.png"
        plot_exit_directions(grid, down, right, map_path.stem, path)
        print(f"  -> saved {path}")


if __name__ == "__main__":
    main()
