# SPDX-License-Identifier: MIT
"""Tests for the sleep-schedule one-liner entry (stdlib unittest)."""

import tempfile
import unittest
from pathlib import Path
from unittest import mock

import main


class TestLine(unittest.TestCase):
    def test_line_fits_gate(self):
        self.assertTrue(1 <= len(main.LINE) <= 140)
        self.assertEqual(main.validate(main.LINE), main.LINE)

    def test_line_is_single_line_review(self):
        self.assertNotIn("\n", main.LINE)
        self.assertIn("sleep schedule", main.LINE)
        self.assertIn("one star", main.LINE)

    def test_line_has_schedule_arc(self):
        # Bedtime, the late-night freedom, and the morning alarm.
        for marker in ("bedtime is 10", "till 3", "7 a.m. alarm"):
            self.assertIn(marker, main.LINE)

    def test_validate_rejects_bad_entries(self):
        for bad in ("", "   ", "two\nlines", "x" * 141, " padded "):
            with self.assertRaises(ValueError):
                main.validate(bad)

    def test_main_writes_exact_line(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "output" / "entry.txt"
            with mock.patch.object(main, "OUTPUT_PATH", out):
                main.main()
            self.assertEqual(out.read_text(encoding="utf-8"), main.LINE)


if __name__ == "__main__":
    unittest.main()
