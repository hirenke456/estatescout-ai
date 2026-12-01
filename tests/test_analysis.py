import unittest

from main import assessment_gap_percent
from main import calculate_gross_rental_yield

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

    def test_invalid_asking_price(self):
        with self.assertRaises(ValueError):
            assessment_gap_percent(-320000, 400000) 

    def test_gross_rental_yield(self):
        self.assertAlmostEqual(
            calculate_gross_rental_yield(320000, 2662),
            9.9825,
            places=4
        )
    
    def test_invalid_purchase_price(self):
        with self.assertRaises(ValueError):
            calculate_gross_rental_yield(0, 2662)

    def test_invalid_monthly_rent(self):
        with self.assertRaises(ValueError):
            calculate_gross_rental_yield(320000, -2662)

    def test_zero_monthly_rent(self):
        self.assertEqual(
            calculate_gross_rental_yield(320000, 0),
            0.0
    ) 

    def test_zero_assessed_value(self):
        with self.assertRaises(ValueError):
            assessment_gap_percent(320000, 0)   

    def test_zero_asking_price(self):
        with self.assertRaises(ValueError):
            assessment_gap_percent(0, 400000)

    def test_zero_both_values(self):
        with self.assertRaises(ValueError):
            assessment_gap_percent(0, 0)

    def test_negative_both_values(self):
        with self.assertRaises(ValueError):
            assessment_gap_percent(-320000, -400000)

    def test_negative_purchase_price(self):
        with self.assertRaises(ValueError):
            calculate_gross_rental_yield(-320000, 2662) 

    def test_equal_asking_and_assessed_value(self):
        self.assertEqual(
            assessment_gap_percent(400000, 400000),
            0.0
    )


    def test_fractional_monthly_rent(self):
        self.assertAlmostEqual(
            calculate_gross_rental_yield(300000, 2500.50),
            10.002,
            places=4
    )


    def test_negative_assessed_value(self):
        with self.assertRaises(ValueError):
            assessment_gap_percent(320000, -400000)
