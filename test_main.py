"""Tests for SmartCalc. Run them with: python -m unittest"""

import contextlib
import io
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import main


class SmartCalcTests(unittest.TestCase):
    def setUp(self):
        # Use a temporary folder so tests never touch your real history.
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name)
        self.history_file = self.folder / "history.json"

        for name, value in [("HISTORY_FILE", self.history_file),
                            ("history", [])]:
            replacement = patch.object(main, name, value)
            replacement.start()
            self.addCleanup(replacement.stop)

    def run_with_inputs(self, function, *args, inputs=()):
        """Run a function with typed answers and return what it printed."""
        output = io.StringIO()
        with patch("builtins.input", side_effect=list(inputs)):
            with contextlib.redirect_stdout(output):
                self.result = function(*args)
        return output.getvalue()

    def test_basic_operations(self):
        cases = [
            ("add", "+", "2", "3", "5"),
            ("subtract", "-", "2", "3", "-1"),
            ("multiply", "*", "2.5", "4", "10"),
            ("divide", "/", "7", "2", "3.5"),
            ("power", "**", "2", "8", "256"),
            ("power", "**", "2", "-1", "0.5"),
            ("add", "+", "0.1", "0.2", "0.3"),
        ]
        for operation, symbol, first, second, expected in cases:
            with self.subTest(expression=f"{first} {symbol} {second}"):
                output = self.run_with_inputs(
                    main.calculate_basic, operation, symbol,
                    inputs=[first, second]
                )
                self.assertIn(f"Result: {expected}\n", output)

    def test_impossible_calculations_show_an_error(self):
        cases = [
            ("divide", "/", "1", "0"),
            ("power", "**", "0", "-1"),
            ("power", "**", "-8", "0.5"),
            ("power", "**", "10", "999"),
            ("multiply", "*", "1e308", "10"),
        ]
        for operation, symbol, first, second in cases:
            with self.subTest(expression=f"{first} {symbol} {second}"):
                output = self.run_with_inputs(
                    main.calculate_basic, operation, symbol,
                    inputs=[first, second]
                )
                self.assertIn("Error:", output)
                self.assertEqual(main.history, [])

    def test_square_root_and_percentage(self):
        root = self.run_with_inputs(
            main.calculate_square_root, inputs=["9"])
        negative = self.run_with_inputs(
            main.calculate_square_root, inputs=["-9"])
        percentage = self.run_with_inputs(
            main.calculate_percentage, inputs=["200", "15"])

        self.assertIn("Result: 3\n", root)
        self.assertIn("Error:", negative)
        self.assertIn("Result: 30\n", percentage)

    def test_get_number_asks_again_until_the_input_is_a_number(self):
        self.run_with_inputs(
            main.get_number, "Number: ", inputs=["abc", "nan", "inf", "7"])
        self.assertEqual(self.result, 7)

    def test_large_results_are_not_rounded_early(self):
        self.assertEqual(main.format_number(1234567.5), "1234567.5")

    def test_history_is_saved_and_can_be_cleared(self):
        self.run_with_inputs(
            main.calculate_basic, "add", "+", inputs=["2", "3"])
        saved = main.load_history()
        self.assertEqual(saved[0]["expression"], "2 + 3")
        self.assertEqual(saved[0]["result"], "5")

        self.run_with_inputs(main.clear_history, inputs=["y"])
        self.assertEqual(main.load_history(), [])

    def test_damaged_history_is_kept_as_a_backup(self):
        self.history_file.write_text('[{"expr')

        self.run_with_inputs(main.load_history)
        self.run_with_inputs(
            main.calculate_basic, "add", "+", inputs=["2", "3"])

        backups = list(self.folder.glob("history.damaged-*.json"))
        self.assertEqual(len(backups), 1)
        self.assertEqual(backups[0].read_text(), '[{"expr')


if __name__ == "__main__":
    unittest.main()
