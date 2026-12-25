"""Unit tests for Cubic 4-Fold Hassett Divisors C_d & Admissibility."""

import unittest

from hodge_cubic_fourfold_hassett import (
    classify_hassett_divisors,
    hassett_gram_matrix,
    is_hassett_admissible_k3,
    is_hassett_special,
)


class TestHodgeHassettDivisors(unittest.TestCase):
    def test_01_admissible_k3_discriminants_up_to_100(self):
        rep = classify_hassett_divisors(100)
        self.assertTrue(rep["all_hodge_riemann_gram_verified"])
        # Classic Hassett (2000) admissible sequence <= 100:
        self.assertEqual(
            rep["admissible_k3_discriminants"],
            [14, 26, 38, 42, 50, 62, 74, 78, 86, 98],
        )
        # C_8 (cubic 4-fold containing a plane) is special but NOT admissible (4 | 8)
        self.assertTrue(is_hassett_special(8))
        self.assertFalse(is_hassett_admissible_k3(8))
        # C_14 (Pfaffian cubic 4-fold) IS admissible
        self.assertTrue(is_hassett_admissible_k3(14))

    def test_02_gram_matrices_and_guards(self):
        self.assertEqual(hassett_gram_matrix(8), ((3, 1), (1, 3)))
        self.assertEqual(hassett_gram_matrix(14), ((3, 1), (1, 5)))
        self.assertEqual(hassett_gram_matrix(12), ((3, 0), (0, 4)))
        with self.assertRaises(ValueError):
            hassett_gram_matrix(10)


if __name__ == "__main__":
    unittest.main(verbosity=2)
