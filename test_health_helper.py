import csv
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from health_helper import main, save_entries


class SaveEntriesTests(unittest.TestCase):
    def test_append_preserves_previous_entries_and_single_header(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "mood_log.csv"
            first = {"time": "2025-01-01T10:00:00", "name": "Alex", "mood": "happy"}
            second = {"time": "2025-01-02T10:00:00", "name": "Alex", "mood": "sad"}
            save_entries([first], path)
            save_entries([second], path)
            with path.open(newline="", encoding="utf-8") as handle:
                reader = csv.DictReader(handle)
                self.assertEqual(reader.fieldnames, ["time", "name", "mood"])
                self.assertEqual(list(reader), [first, second])

    def test_empty_entries_do_not_create_file(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "mood_log.csv"
            save_entries([], path)
            self.assertFalse(path.exists())

    def test_invalid_mood_is_not_recorded(self):
        with patch("builtins.input", side_effect=["Alex", "unknown", "happy", "exit"]), \
             patch("health_helper.save_entries") as save, \
             patch("health_helper.plot_entries") as plot, \
             patch("builtins.print"):
            main()
        entries = save.call_args.args[0]
        self.assertEqual(len(entries), 1)
        self.assertEqual(entries[0]["mood"], "happy")
        plot.assert_called_once_with(entries, "Alex")


if __name__ == "__main__":
    unittest.main()
