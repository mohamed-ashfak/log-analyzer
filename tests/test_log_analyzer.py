import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from log_analyzer import analyze

class TestAnalyze(unittest.TestCase):
    def test_counts_levels(self):
        with tempfile.NamedTemporaryFile("w", delete=False) as f:
            f.write("INFO start\nERROR boom\nWARN careful\nWARNING again\nplain line\n")
            name = f.name
        total, counts = analyze(name)
        os.unlink(name)
        self.assertEqual(total, 5)
        self.assertEqual(counts["INFO"], 1)
        self.assertEqual(counts["ERROR"], 1)
        self.assertEqual(counts["WARNING"], 2)  # WARN + WARNING together

    def test_empty_file(self):
        with tempfile.NamedTemporaryFile("w", delete=False) as f:
            name = f.name
        total, counts = analyze(name)
        os.unlink(name)
        self.assertEqual(total, 0)
        self.assertEqual(sum(counts.values()), 0)

if __name__ == "__main__":
    unittest.main()
