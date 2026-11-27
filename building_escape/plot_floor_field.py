"""Heatmaps of the static floor field for every map (issue #5).

Run from the repo root:  python -m building_escape.plot_floor_field
The plots are written to output/plots/.
"""
from pathlib import Path        # file paths that work on Windows, macOS and Linux

import matplotlib
matplotlib.use("Agg")           # write image files only, no window
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import ListedColormap

from building_escape.floor_field import compute_static_floor_field
from building_escape.floor_plan import CELL_SIZE_M, EXIT, FLOOR, WALL, load_map_from_png

MAPS_DIR = Path(__file__).parent.parent / "maps"             # repo_root/maps
OUT_DIR = Path(__file__).parent.parent / "output" / "plots"  # repo_root/output/plots (not committed)


def plot_floor_field_heatmap(grid, field, title, path):
    """Save a heatmap of the SFF: floor coloured by distance to the exit, walls black, exits red."""
    height, width = grid.shape
    extent = (0, width * CELL_SIZE_M, height * CELL_SIZE_M, 0)  # axes in metres, row 0 at the top like the PNG
    fig, ax = plt.subplots(figsize=(8, 6))
    floor_field = np.ma.masked_where(grid != FLOOR, field)      # only floor cells get a colour from the scale
    image = ax.imshow(floor_field, cmap="viridis", extent=extent)
    ax.imshow(np.ma.masked_where(grid != WALL, grid), cmap=ListedColormap(["black"]), extent=extent)
    ax.imshow(np.ma.masked_where(grid != EXIT, grid), cmap=ListedColormap(["red"]), extent=extent)
    fig.colorbar(image, ax=ax, label="walking distance to the nearest exit [m]")
    ax.set_xlabel("x [m]")
    ax.set_ylabel("y [m]")
    ax.set_title(f"Static floor field: {title}  (black = wall, red = exit)")
    fig.savefig(path, dpi=120, bbox_inches="tight")
    plt.close(fig)


def main():
    """Plot the SFF heatmap of every map PNG in maps/."""
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for map_path in sorted(MAPS_DIR.glob("*.png")):
        grid = load_map_from_png(map_path)
        path = OUT_DIR / f"{map_path.stem}_sff.png"
        plot_floor_field_heatmap(grid, compute_static_floor_field(grid), map_path.stem, path)
        print(f"  -> saved {path}")


if __name__ == "__main__":
    main()
