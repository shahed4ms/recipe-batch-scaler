import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def run(path):
    return subprocess.run(
        [sys.executable, str(ROOT / "scale.py"), str(path), "2", "3"],
        capture_output=True,
        text=True,
    )


class ScaleTests(unittest.TestCase):
    def test_scales_fractions_and_decimals_exactly(self):
        result = run(ROOT / "demo.csv")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.splitlines(), [
            "ingredient,amount,unit", "oats,3/4,cup", "milk,300,ml", "cinnamon,3/8,tsp",
        ])

    def test_zero_denominator_rejects_entire_recipe(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "broken.csv"
            path.write_text("ingredient,amount,unit\noats,1/2,cup\nmilk,1/0,ml\n", encoding="utf-8")
            result = run(path)
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, "")
        self.assertIn("row 3", result.stderr)
