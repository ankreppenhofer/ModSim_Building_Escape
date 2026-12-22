"""Tests for movement probabilities (issue #8).

Run from the repo root:  python3 -m unittest discover -s tests -v
"""
import unittest

import numpy as np

from building_escape.floor_field import compute_static_floor_field
from building_escape.floor_plan import FLOOR
from building_escape.generate_maps import MAPS, build_map
from building_escape.movement import NEIGHBOUR_OFFSETS, choose_target, movement_probabilities


def field_with_neighbours(values):
    """A 3x3 field whose centre (1, 1) is the current cell; values are in NEIGHBOUR_OFFSETS order."""
    field = np.full((3, 3), np.inf)
    field[1, 1] = 5.0
    for (row_step, col_step), value in zip(NEIGHBOUR_OFFSETS, values):
        field[1 + row_step, 1 + col_step] = value
    return field


class ProbabilityTests(unittest.TestCase):
    def test_probabilities_sum_to_one(self):
        field = field_with_neighbours([1, 2, 3, 4, 5, 6, 7, 8])
        self.assertAlmostEqual(movement_probabilities(field, 1, 1, 2.0).sum(), 1.0)

    def test_matches_exponential_formula(self):
        values = [0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5]
        k = 1.7
        field = field_with_neighbours(values)
        expected = np.exp(-k * np.array(values))
        expected = expected / expected.sum()
        np.testing.assert_allclose(movement_probabilities(field, 1, 1, k), expected)

    def test_walls_have_probability_zero_and_floor_is_positive(self):
        field = field_with_neighbours([0.5, np.inf, 1.0, np.inf, 1.0, 2.0, 2.0, np.inf])
        probabilities = movement_probabilities(field, 1, 1, 3.0)
        wall_indices = [1, 3, 7]
        floor_indices = [0, 2, 4, 5, 6]
        for index in wall_indices:
            self.assertEqual(probabilities[index], 0.0)
        for index in floor_indices:
            self.assertGreater(probabilities[index], 0.0)

    def test_outside_the_map_has_probability_zero(self):
        field = np.array([[0.0, 1.0], [1.0, 2.0]])
        probabilities = movement_probabilities(field, 0, 0, 1.0)
        outside = [i for i, (r, c) in enumerate(NEIGHBOUR_OFFSETS) if not (0 <= r < 2 and 0 <= c < 2)]
        self.assertTrue(outside)
        for index in outside:
            self.assertEqual(probabilities[index], 0.0)
        self.assertAlmostEqual(probabilities.sum(), 1.0)

    def test_higher_k_prefers_smaller_field_values(self):
        field = field_with_neighbours([0.5, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0])
        low = movement_probabilities(field, 1, 1, 1.0)[0]
        high = movement_probabilities(field, 1, 1, 5.0)[0]
        self.assertGreater(high, low)

    def test_k_zero_is_uniform_over_reachable_neighbours(self):
        field = field_with_neighbours([0.5, np.inf, 1.0, 2.0, np.inf, 3.0, 4.0, 5.0])
        probabilities = movement_probabilities(field, 1, 1, 0.0)
        reachable = np.isfinite(field[1 + np.array([r for r, _ in NEIGHBOUR_OFFSETS]),
                                      1 + np.array([c for _, c in NEIGHBOUR_OFFSETS])])
        np.testing.assert_allclose(probabilities[reachable], 1 / reachable.sum())

    def test_large_field_values_do_not_underflow(self):
        field = field_with_neighbours([1e6, 1e6 + 1, 1e6 + 2, 1e6, 1e6, 1e6, 1e6, 1e6])
        probabilities = movement_probabilities(field, 1, 1, 10.0)
        self.assertTrue(np.all(np.isfinite(probabilities)))
        self.assertAlmostEqual(probabilities.sum(), 1.0)

    def test_negative_k_is_rejected(self):
        field = field_with_neighbours([1, 1, 1, 1, 1, 1, 1, 1])
        with self.assertRaises(ValueError):
            movement_probabilities(field, 1, 1, -1.0)

    def test_no_reachable_neighbour_is_rejected(self):
        field = field_with_neighbours([np.inf] * 8)
        with self.assertRaises(ValueError):
            movement_probabilities(field, 1, 1, 1.0)


class ChooseTargetTests(unittest.TestCase):
    def test_target_is_a_neighbour_never_the_current_cell(self):
        field = field_with_neighbours([1, 2, 3, 4, 5, 6, 7, 8])
        rng = np.random.default_rng(0)
        for _ in range(500):
            target = choose_target(field, 1, 1, 2.0, rng)
            self.assertNotEqual(target, (1, 1))
            self.assertIn((target[0] - 1, target[1] - 1), NEIGHBOUR_OFFSETS)

    def test_target_is_never_a_wall(self):
        field = field_with_neighbours([np.inf, 1.0, np.inf, 1.0, np.inf, 1.0, np.inf, 1.0])
        rng = np.random.default_rng(1)
        for _ in range(500):
            row, col = choose_target(field, 1, 1, 2.0, rng)
            self.assertTrue(np.isfinite(field[row, col]))

    def test_same_seed_gives_same_targets(self):
        field = field_with_neighbours([1, 2, 3, 4, 5, 6, 7, 8])
        first_rng, second_rng = np.random.default_rng(3), np.random.default_rng(3)
        first = [choose_target(field, 1, 1, 1.0, first_rng) for _ in range(50)]
        second = [choose_target(field, 1, 1, 1.0, second_rng) for _ in range(50)]
        self.assertEqual(first, second)

    def test_different_seeds_give_different_targets(self):
        field = field_with_neighbours([1, 2, 3, 4, 5, 6, 7, 8])
        first = [choose_target(field, 1, 1, 1.0, np.random.default_rng(3)) for _ in range(50)]
        second = [choose_target(field, 1, 1, 1.0, np.random.default_rng(4)) for _ in range(50)]
        self.assertNotEqual(first, second)


class InputValidationTests(unittest.TestCase):
    def test_nan_k_is_rejected(self):
        field = field_with_neighbours([1, 1, 1, 1, 1, 1, 1, 1])
        with self.assertRaises(ValueError):
            movement_probabilities(field, 1, 1, np.nan)

    def test_infinite_k_is_rejected(self):
        field = field_with_neighbours([1, 1, 1, 1, 1, 1, 1, 1])
        with self.assertRaises(ValueError):
            movement_probabilities(field, 1, 1, np.inf)

    def test_position_outside_the_map_is_rejected(self):
        field = field_with_neighbours([1, 1, 1, 1, 1, 1, 1, 1])
        for row, col in [(-1, 1), (3, 1), (1, -1), (1, 3)]:
            with self.subTest(row=row, col=col), self.assertRaises(ValueError):
                movement_probabilities(field, row, col, 1.0)

    def test_wall_as_current_cell_is_rejected(self):
        field = field_with_neighbours([1, 1, 1, 1, 1, 1, 1, 1])
        field[1, 1] = np.inf
        with self.assertRaises(ValueError):
            movement_probabilities(field, 1, 1, 1.0)

    def test_choose_target_rejects_nan_k(self):
        field = field_with_neighbours([1, 1, 1, 1, 1, 1, 1, 1])
        with self.assertRaises(ValueError):
            choose_target(field, 1, 1, np.nan, np.random.default_rng(0))


class GeneratedMapTests(unittest.TestCase):
    def test_probabilities_sum_to_one_for_every_walkable_cell(self):
        for name, description in MAPS.items():
            with self.subTest(map=name):
                grid = build_map(**description)
                field = compute_static_floor_field(grid)
                for row, col in np.argwhere((grid == FLOOR) & np.isfinite(field)):
                    self.assertAlmostEqual(movement_probabilities(field, row, col, 2.0).sum(), 1.0)


if __name__ == "__main__":
    unittest.main()