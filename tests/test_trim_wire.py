import unittest

from examples.trim_wire import Interval, trim_wire


class TrimWireTests(unittest.TestCase):
    def test_keeps_protected_sections_and_applies_margin_on_both_ends(self):
        self.assertEqual(
            trim_wire(Interval(0, 42), [Interval(24, 27), Interval(8, 10)], margin=2),
            Interval(6, 29),
        )

    def test_rejects_missing_contacts(self):
        with self.assertRaisesRegex(ValueError, "protected"):
            trim_wire(Interval(0, 42), [], margin=1)

    def test_rejects_insufficient_original_margin(self):
        with self.assertRaisesRegex(ValueError, "retention margin"):
            trim_wire(Interval(0, 42), [Interval(1, 5)], margin=2)

    def test_keeps_existing_wire_if_both_ends_are_already_at_the_limit(self):
        self.assertEqual(trim_wire(Interval(0, 8), [Interval(2, 6)], margin=2), Interval(0, 8))

    def test_rejects_invalid_bounds_and_margin(self):
        with self.assertRaises(ValueError):
            Interval(2, 2)
        with self.assertRaises(ValueError):
            trim_wire(Interval(0, 8), [Interval(2, 6)], margin=float("nan"))


if __name__ == "__main__":
    unittest.main()
