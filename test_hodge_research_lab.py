"""Unit tests for the UNA Hodge Conjecture Research Lab (V0.1)."""

import unittest

from hodge_research_engine import (
    hypersurface_hodge_diamond,
    run_hodge_research_suite,
)


class TestHodgeResearchLab(unittest.TestCase):
    def test_01_surfaces_in_cp3_cubic_k3_quintic(self):
        cubic = hypersurface_hodge_diamond(3, 3)
        self.assertEqual(cubic["middle_hodge_row"], [0, 7, 0])
        self.assertEqual(cubic["euler_characteristic_chi"], 9)

        k3 = hypersurface_hodge_diamond(4, 3)
        self.assertEqual(k3["middle_hodge_row"], [1, 20, 1])
        self.assertEqual(k3["betti_numbers"], [1, 0, 22, 0, 1])
        self.assertEqual(k3["euler_characteristic_chi"], 24)

        quintic_surf = hypersurface_hodge_diamond(5, 3)
        self.assertEqual(quintic_surf["middle_hodge_row"], [4, 45, 4])
        self.assertEqual(quintic_surf["euler_characteristic_chi"], 55)

    def test_02_quintic_calabi_yau_3fold(self):
        cy3 = hypersurface_hodge_diamond(5, 4)
        self.assertEqual(cy3["middle_hodge_row"], [1, 101, 101, 1])
        self.assertEqual(cy3["hodge_numbers"]["h^(1,1)"], 1)
        self.assertEqual(cy3["hodge_numbers"]["h^(2,1)"], 101)
        self.assertEqual(cy3["betti_numbers"], [1, 0, 1, 204, 1, 0, 1])
        self.assertEqual(cy3["euler_characteristic_chi"], -200)

    def test_03_cubic_4fold_codimension2_arena(self):
        c4 = hypersurface_hodge_diamond(3, 5)
        self.assertEqual(c4["middle_hodge_row"], [0, 1, 21, 1, 0])
        self.assertEqual(c4["betti_numbers"], [1, 0, 1, 0, 23, 0, 1, 0, 1])
        self.assertEqual(c4["euler_characteristic_chi"], 27)

    def test_04_fail_closed_guards_and_suite_contract(self):
        with self.assertRaises(ValueError):
            hypersurface_hodge_diamond(0, 3)
        with self.assertRaises(ValueError):
            hypersurface_hodge_diamond(4, 1)
        report = run_hodge_research_suite()
        self.assertTrue(report["all_symmetries_verified"])
        self.assertEqual(report["authorship_provenance"], "EXTERNALLY_ASSISTED_RESEARCH_PROTOTYPE_NOT_NATIVE_UNA")
        self.assertIn("REMAINS_OPEN", report["epistemic_abstention"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
