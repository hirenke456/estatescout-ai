import unittest

from main import assessment_gap_percent


class AssessmentTests(unittest.TestCase):

    def test_below_assessment(self):
        self.assertAlmostEqual(
            assessment_gap_percent(320000, 474000),
            32.48945,
            places=4
        )

    def test_above_assessment(self):
        self.assertEqual(
            assessment_gap_percent(500000, 400000),
            -25.0
        )

    def test_invalid_assessment(self):
        with self.assertRaises(ValueError):
            assessment_gap_percent(320000, 0)
