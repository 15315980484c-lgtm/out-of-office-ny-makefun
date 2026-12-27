import tempfile
import unittest
from pathlib import Path

import main


class TestEntry(unittest.TestCase):
    def test_length(self):
        self.assertGreaterEqual(len(main.ENTRY), 1)
        self.assertLessEqual(len(main.ENTRY), 280)
        self.assertGreaterEqual(len(main.ENTRY), 120)
        self.assertLessEqual(len(main.ENTRY), 160)

    def test_one_sentence(self):
        self.assertTrue(main.ENTRY.endswith("."))
        self.assertEqual(main.ENTRY.count("."), 1)
        self.assertNotIn("!", main.ENTRY)
        self.assertNotIn("?", main.ENTRY)
        self.assertNotIn("\n", main.ENTRY)

    def test_writes_output(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "entry.txt"
            written = main.write_entry([target])
            self.assertEqual(written, [target])
            self.assertEqual(target.read_text(encoding="utf-8").strip(), main.ENTRY)

    def test_missing_output_does_not_crash(self):
        # A target under a file (not a directory) cannot be created;
        # write_entry must swallow that instead of crashing.
        with tempfile.TemporaryDirectory() as tmp:
            blocker = Path(tmp) / "blocker"
            blocker.write_text("x", encoding="utf-8")
            written = main.write_entry([blocker / "entry.txt"])
            self.assertEqual(written, [])


if __name__ == "__main__":
    unittest.main()
