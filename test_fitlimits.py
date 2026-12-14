import unittest
from fitlimits import calculate


class FitTests(unittest.TestCase):
    def test_dimensions(self):
        result = calculate("20", "0", ".021", "-.020", "-.007")
        self.assertEqual(result, dict(hole_mm=["20", "20.021"],
                                      shaft_mm=["19.980", "19.993"],
                                      clearance_mm=["0.007", "0.041"], fit="clearance"))

    def test_boundaries(self):
        for lo, hi, expected in [
            ("-2", "-1", "interference"), ("-1", "1", "transition"),
            ("0", "1", "clearance"), ("-1", "0", "interference"),
            ("0", "0", "line-to-line")]:
            with self.subTest(lo=lo, hi=hi):
                self.assertEqual(calculate("10", lo, hi, "0", "0")["fit"], expected)

    def test_invalid(self):
        for args in [("NaN", "0", "0", "0", "0"), ("1", "-1", "0", "0", "0"),
                     ("2", "0", "0", "1", "0"), ("2", "1", "0", "0", "0"),
                     ("0", "1", "2", "1", "2"), ("2", "0", "1", "0", ".0000001")]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                calculate(*args)
