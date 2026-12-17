import sys
import unittest
from dataclasses import replace
from datetime import date
from pathlib import Path

if __name__ == "__main__" and not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.stovall import SYNTHETIC_CELLS, Cell, age_on, calculate


class TestStovall(unittest.TestCase):
    def test_age_changes_on_birthday(self):
        birthday = date(2000, 1, 2)
        self.assertEqual(age_on(birthday, date(2025, 1, 1)), 24)
        self.assertEqual(age_on(birthday, date(2025, 1, 2)), 25)

    def test_future_birth_date_rejected(self):
        with self.assertRaises(ValueError):
            age_on(date(2000, 1, 2), date(2000, 1, 1))

    def test_funnel(self):
        r = calculate(SYNTHETIC_CELLS, (25, 58))
        self.assertEqual(r.cells_used, 4)
        self.assertEqual(r.demographic, 3500)
        self.assertAlmostEqual(r.receptive, 466)
        self.assertAlmostEqual(r.encounter_feasible, 209.5)
        self.assertAlmostEqual(r.per_10000_eligible, 598.5714285714)
        self.assertTrue(0 <= r.encounter_feasible <= r.receptive <= r.demographic)

    def test_game_night_changes_only_opportunity(self):
        cells = [
            replace(c, p_encounter_given_mutual=0.75) if c.cell_id == 'synthetic_35_44' else c
            for c in SYNTHETIC_CELLS
        ]
        result = calculate(cells, (25, 58))
        self.assertEqual(result.demographic, 3500)
        self.assertAlmostEqual(result.receptive, 466)
        self.assertAlmostEqual(result.encounter_feasible, 257.5)

    def test_empty_population_has_no_rate(self):
        self.assertIsNone(calculate([]).per_10000_eligible)
        result = calculate(SYNTHETIC_CELLS, (18, 24))
        self.assertEqual(result.encounter_feasible, 0)
        self.assertIsNone(result.per_10000_eligible)

    def test_zero_and_full_opportunity_rates(self):
        for mutual, encounter, rate in [(0, 1, 0), (1, 0, 0), (1, 1, 10_000)]:
            with self.subTest(mutual=mutual, encounter=encounter):
                result = calculate([Cell('a', 18, 18, 2, mutual, encounter)])
                self.assertEqual(result.per_10000_eligible, rate)

    def test_large_finite_counts(self):
        cell = Cell('a', 18, 25, 1e308, .1, .5)
        self.assertAlmostEqual(calculate([cell]).per_10000_eligible, 500)
        with self.assertRaises(ValueError):
            calculate([cell, replace(cell, cell_id='b')])

    def test_invalid_age_ranges_rejected_in_cells_and_filters(self):
        for bounds in [(17, 24), (25, 24), (18.5, 24), (18, float('nan'))]:
            with self.subTest(bounds=bounds):
                with self.assertRaises(ValueError):
                    calculate([Cell('a', *bounds, 100, .2, .3)])
                with self.assertRaises(ValueError):
                    calculate(SYNTHETIC_CELLS, bounds)

    def test_blank_cell_id_rejected(self):
        with self.assertRaises(ValueError):
            calculate([Cell('  ', 25, 30, 100, .2, .3)])

    def test_older_adults_included(self):
        r = calculate([Cell('older', 55, 58, 400, .12, .35)], (25, 58))
        self.assertGreater(r.encounter_feasible, 0)

    def test_partial_cell_rejected(self):
        with self.assertRaises(ValueError):
            calculate([Cell('a', 20, 30, 100, .2, .3)], (25, 58))

    def test_duplicate_rejected(self):
        c = Cell('a', 25, 30, 100, .2, .3)
        with self.assertRaises(ValueError):
            calculate([c, c])

    def test_bad_probability_rejected(self):
        with self.assertRaises(ValueError):
            calculate([Cell('a', 25, 30, 100, 1.2, .3)])

    def test_unfiltered_includes_older(self):
        self.assertEqual(calculate(SYNTHETIC_CELLS).demographic, 4200)


if __name__ == '__main__':
    unittest.main()
