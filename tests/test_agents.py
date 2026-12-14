"""Tests for agent representation and initialization (issue #7).

Run from the repo root:  python -m unittest discover -s tests -v
"""
import unittest

import numpy as np

from building_escape.agents import place_agents, walkable_cells
from building_escape.floor_field import compute_static_floor_field
from building_escape.floor_plan import EXIT, FLOOR, WALL
from building_escape.generate_maps import MAPS, build_map

SEALED_MAP = np.array([
    [WALL, WALL, WALL, WALL,  WALL, WALL,  WALL, WALL],
    [WALL, FLOOR, FLOOR, EXIT, WALL, FLOOR, FLOOR, WALL],
    [WALL, FLOOR, FLOOR, WALL, WALL, FLOOR, FLOOR, WALL],
    [WALL, WALL, WALL, WALL,  WALL, WALL,  WALL, WALL],
], dtype=np.uint8)
LEFT_ROOM = {(1, 1), (1, 2), (2, 1), (2, 2)}


def positions(agents):
    return [(agent.row, agent.col) for agent in agents]


class WalkableCellTests(unittest.TestCase):
    def test_sealed_room_is_not_walkable(self):
        field = compute_static_floor_field(SEALED_MAP)
        cells = {tuple(cell) for cell in walkable_cells(SEALED_MAP, field)}
        self.assertEqual(cells, LEFT_ROOM)

    def test_exit_and_wall_are_not_walkable(self):
        field = compute_static_floor_field(SEALED_MAP)
        cells = {tuple(cell) for cell in walkable_cells(SEALED_MAP, field)}
        self.assertNotIn((1, 3), cells)
        self.assertNotIn((2, 3), cells)


class PlaceAgentsTests(unittest.TestCase):
    def setUp(self):
        self.field = compute_static_floor_field(SEALED_MAP)

    def test_places_requested_number_of_agents(self):
        agents = place_agents(SEALED_MAP, self.field, 3, seed=0)
        self.assertEqual(len(agents), 3)
        self.assertEqual([agent.agent_id for agent in agents], [0, 1, 2])

    def test_every_agent_has_a_valid_position(self):
        for seed in range(50):
            for agent in place_agents(SEALED_MAP, self.field, 4, seed=seed):
                self.assertIn((agent.row, agent.col), LEFT_ROOM)

    def test_no_two_agents_share_a_cell(self):
        for seed in range(50):
            pos = positions(place_agents(SEALED_MAP, self.field, 4, seed=seed))
            self.assertEqual(len(pos), len(set(pos)))

    def test_all_walkable_cells_can_be_filled(self):
        agents = place_agents(SEALED_MAP, self.field, len(LEFT_ROOM), seed=1)
        self.assertEqual(set(positions(agents)), LEFT_ROOM)

    def test_zero_agents_is_allowed(self):
        self.assertEqual(place_agents(SEALED_MAP, self.field, 0, seed=1), [])

    def test_too_many_agents_is_rejected(self):
        with self.assertRaises(ValueError):
            place_agents(SEALED_MAP, self.field, len(LEFT_ROOM) + 1, seed=1)

    def test_negative_count_is_rejected(self):
        with self.assertRaises(ValueError):
            place_agents(SEALED_MAP, self.field, -1, seed=1)

    def test_non_integer_count_is_rejected(self):
        for bad in (2.5, "3", None, True):
            with self.subTest(n_agents=bad), self.assertRaises(TypeError):
                place_agents(SEALED_MAP, self.field, bad, seed=1)

    def test_same_seed_gives_same_placement(self):
        first = positions(place_agents(SEALED_MAP, self.field, 3, seed=42))
        second = positions(place_agents(SEALED_MAP, self.field, 3, seed=42))
        self.assertEqual(first, second)

    def test_different_seeds_can_give_different_placement(self):
        placements = {tuple(positions(place_agents(SEALED_MAP, self.field, 1, seed=s))) for s in range(20)}
        self.assertGreater(len(placements), 1)

    def test_field_shape_mismatch_is_rejected(self):
        with self.assertRaises(ValueError):
            place_agents(SEALED_MAP, self.field[:-1], 1, seed=1)

    def test_generated_maps_never_place_on_walls_or_exits(self):
        for name, description in MAPS.items():
            with self.subTest(map=name):
                grid = build_map(**description)
                field = compute_static_floor_field(grid)
                for agent in place_agents(grid, field, 50, seed=7):
                    self.assertEqual(grid[agent.row, agent.col], FLOOR)
                    self.assertTrue(np.isfinite(field[agent.row, agent.col]))


if __name__ == "__main__":
    unittest.main()