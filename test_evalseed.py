import tempfile, unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import evalseed

class EvalSeedTests(unittest.TestCase):
    def test_correction_appends_a_row(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "eval.jsonl"
            evalseed.correct(path, "summary", "too long", "short")
            rows = evalseed.read_rows(path)
            self.assertEqual(rows[0]["fix"], "short")

    def test_identical_text_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                evalseed.correct(Path(tmp) / "eval.jsonl", "summary", "same", "same")

    def test_two_corrections_keep_order(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "eval.jsonl"
            evalseed.correct(path, "one", "bad", "good")
            evalseed.correct(path, "two", "bad", "better")
            self.assertEqual([row["task"] for row in evalseed.read_rows(path)], ["one", "two"])

    def test_missing_file_reads_empty(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(evalseed.read_rows(Path(tmp) / "missing.jsonl"), [])

if __name__ == "__main__":
    unittest.main()
