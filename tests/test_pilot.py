import unittest
from marketduck.pilot import controls, permutation_test, score


class PilotTests(unittest.TestCase):
    def test_known_correlation(self):
        self.assertAlmostEqual(score([-1, 2, -3, 4]), 1)

    def test_constant(self):
        with self.assertRaises(ValueError):
            score([1, -1, 1])

    def test_repeatable_and_immutable(self):
        data = [1, 4, 2, 3, 5]
        saved = data.copy()
        self.assertEqual(permutation_test(data, 19), permutation_test(data, 19))
        self.assertEqual(data, saved)

    def test_positive_control(self):
        self.assertLessEqual(permutation_test(controls()['Clustered'], 99)[1], .05)

    def test_invalid_repeats(self):
        with self.assertRaises(ValueError):
            permutation_test([1, 2, 3], 0)
