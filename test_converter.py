import unittest

from converter import convert


class ConverterTests(unittest.TestCase):
    def test_length(self):
        self.assertEqual(convert(2, "km", "m"), 2000)
        self.assertEqual(convert(250, "cm", "m"), 2.5)

    def test_temperature(self):
        self.assertEqual(convert(100, "C", "F"), 212)
        self.assertEqual(convert(32, "F", "C"), 0)

    def test_weight(self):
        self.assertEqual(convert(10, "kg", "lb"), 22.0462)
        self.assertEqual(convert(22.0462, "lb", "kg"), 10)

    def test_same_unit(self):
        self.assertEqual(convert(7, "m", "m"), 7)

    def test_unknown_pair(self):
        with self.assertRaises(KeyError):
            convert(1, "km", "kg")


if __name__ == "__main__":
    unittest.main()
