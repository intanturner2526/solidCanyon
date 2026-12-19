import io
import unittest
from contextlib import redirect_stderr, redirect_stdout

from solidcanyon.core import main, relief


class ReliefTests(unittest.TestCase):
    def test_unsorted_profile(self):
        self.assertEqual(relief([120.5, 80.0, 150.0, 95.0]), 70.0)

    def test_negative_elevations(self):
        self.assertEqual(relief([-30.0, -5.0, -20.0]), 25.0)

    def test_single_sample(self):
        self.assertEqual(relief([42.0]), 0.0)

    def test_accepts_generator(self):
        self.assertEqual(relief(float(n) for n in range(4)), 3.0)

    def test_empty_profile(self):
        with self.assertRaisesRegex(ValueError, "at least one"):
            relief([])

    def test_nonfinite_samples(self):
        for value in (float("nan"), float("inf"), float("-inf")):
            with self.subTest(value=value):
                with self.assertRaisesRegex(ValueError, "must be finite"):
                    relief([0.0, value])

    def test_overflowing_range(self):
        with self.assertRaisesRegex(ValueError, "too large"):
            relief([-1e308, 1e308])

    def test_cli_output(self):
        output = io.StringIO()
        with redirect_stdout(output):
            status = main(["120", "80", "150"])
        self.assertEqual(status, 0)
        self.assertEqual(output.getvalue(), "Relief: 70\n")

    def test_cli_rejects_nonfinite_input(self):
        errors = io.StringIO()
        with redirect_stderr(errors):
            with self.assertRaises(SystemExit) as raised:
                main(["nan"])
        self.assertEqual(raised.exception.code, 2)
        self.assertIn("elevations must be finite", errors.getvalue())


if __name__ == "__main__":
    unittest.main()
