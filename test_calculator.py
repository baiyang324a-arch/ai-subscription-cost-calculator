import subprocess
import sys
import unittest
from pathlib import Path


class CalculatorCLITest(unittest.TestCase):
    def test_default_cli_runs_cleanly(self):
        script = Path(__file__).with_name("calculator.py")
        res = subprocess.run(
            [sys.executable, str(script), "--turns", "40", "--days", "22", "--input-tokens", "3500", "--output-tokens", "600", "--rate", "7.25"],
            capture_output=True,
            text=True,
            check=True,
        )
        self.assertIn("ChatGPT Plus", res.stdout)
        self.assertIn("Google AI Pro", res.stdout)
        self.assertIn("Claude Pro", res.stdout)

    def test_heavy_usage_recommends_subscription(self):
        script = Path(__file__).with_name("calculator.py")
        res = subprocess.run(
            [sys.executable, str(script), "--turns", "60", "--days", "25", "--input-tokens", "12000", "--output-tokens", "1200", "--rate", "7.25"],
            capture_output=True,
            text=True,
            check=True,
        )
        self.assertIn("Monthly Plan", res.stdout)


if __name__ == "__main__":
    unittest.main()
