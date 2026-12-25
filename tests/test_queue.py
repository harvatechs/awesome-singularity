"""Offline regression tests for the research queue (adapted from starter kit)."""
from __future__ import annotations

import json
import unittest

from scripts.queue import ROOT, render


class QueueTests(unittest.TestCase):
    def setUp(self) -> None:
        self.row = json.loads((ROOT / "data/queue/leads.json").read_text(encoding="utf-8"))[0]

    def test_valid_queue_row(self) -> None:
        self.assertIn(self.row["url"], render([self.row]))

    def test_bad_inputs_rejected(self) -> None:
        for change in (
            {"url": "javascript:alert(1)"},
            {"status": "solved"},
            {"title": "[fake](url)"},
            {"next": ""},
            {"url": " "},
            {"prize": "awarded"},
        ):
            with self.subTest(change=change), self.assertRaises(ValueError):
                render([dict(self.row, **change)])

    def test_duplicate_id_rejected(self) -> None:
        with self.assertRaises(ValueError):
            render([self.row, dict(self.row, url="https://example.org/other")])


if __name__ == "__main__":
    unittest.main()
