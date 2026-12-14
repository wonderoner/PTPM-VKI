import unittest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))

from converter import Converter

class TestConverter(unittest.TestCase):

    def test_above_100_7(self):
        self.assertEqual(Converter.do(100.7), 1000)
        self.assertEqual(Converter.do(150.0), 1000)
        self.assertEqual(Converter.do(999.9), 1000)

    def test_positive_less_than_100_7(self):
        self.assertEqual(Converter.do(0.1), 0)
        self.assertEqual(Converter.do(50.9), 50)
        self.assertEqual(Converter.do(100.6), 100)

    def test_zero_raises(self):
        with self.assertRaises(ValueError):
            Converter.do(0.0)

    def test_negative_from_minus_30_4_to_zero(self):
        self.assertEqual(Converter.do(-0.1), -5)
        self.assertEqual(Converter.do(-15.7), -20)
        self.assertEqual(Converter.do(-30.4), -35)

    def test_below_minus_30_5(self):
        self.assertEqual(Converter.do(-30.5), -2000)
        self.assertEqual(Converter.do(-94.5), -2000)
        self.assertEqual(Converter.do(-1000.0), -2000)


    def test_test(self):
        self.assertEqual(Converter.do(160.0), 1000)



if __name__ == "__main__":
    unittest.main()