"""The text preview must describe the page the desktop draws, not the raw files."""

from __future__ import annotations

import importlib.util
import json
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest import mock

_ROOT = Path(__file__).resolve().parent.parent
_SPEC = importlib.util.spec_from_file_location("bot_hq_preview", _ROOT / "preview.py")
preview = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(preview)
api = preview._load_reader()


class PreviewTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name)
        patcher = mock.patch.object(api, "_bot_home_dir", return_value=self.home)
        patcher.start()
        self.addCleanup(patcher.stop)

    def render(self, widgets=None, data=None, **schema):
        if widgets is not None:
            (self.home / "schema.json").write_text(json.dumps({"version": 1, "widgets": widgets, **schema}))
            payload = {"updated_at": datetime.now(timezone.utc).isoformat(), "widgets": data or {}}
            (self.home / "data.json").write_text(json.dumps(payload))

        return preview.render_home(api.read_home("monitor"))

    def test_half_cards_pair_up_and_full_cards_take_a_row(self):
        widgets = [{"id": i, "width": w} for i, w in [("a", "half"), ("b", "half"), ("c", "full"), ("d", "half")]]
        rows = preview._layout_rows(widgets)

        self.assertEqual([[w["id"] for w in row] for row in rows], [["a", "b"], ["c"], ["d"]])

    def test_a_half_card_before_a_full_one_reports_the_blank_space(self):
        text = self.render(
            [{"id": "a", "type": "markdown"}, {"id": "b", "type": "markdown", "width": "full"}],
            {"a": {"text": "hello"}, "b": {"text": "world"}},
        )

        self.assertIn("[right half] (blank space)", text)
        self.assertIn("'a' is alone in row 1", text)

    def test_a_clean_home_has_no_findings(self):
        text = self.render(
            [{"id": "k", "type": "kpi", "title": "Snapshot", "width": "full"}],
            {"k": {"items": [{"label": "Open", "value": "6", "delta": "+2", "tone": "good"}]}},
            title="Ops",
            toolbar=[{"id": "go", "label": "Run now", "type": "open_chat", "primary": True}],
        )

        self.assertIn("# Ops", text)
        self.assertIn("Toolbar: [Run now*]", text)
        self.assertIn("Open: 6 (+2) <good>", text)
        self.assertIn("- No problems found.", text)

    def test_line_buttons_show_their_labels(self):
        text = self.render(
            [{"id": "l", "type": "list", "width": "full",
              "buttons": [{"id": "fix", "label": "Fix it", "type": "open_chat"}]}],
            {"l": {"items": [{"id": "x", "title": "Disk full", "buttons": ["fix"]}]}},
        )

        self.assertIn("* Disk full  [Fix it]", text)

    def test_empty_skipped_and_undeclared_widgets_are_reported(self):
        text = self.render(
            [{"id": "e", "type": "table", "empty": "Nothing yet."}, {"id": "s", "type": "iframe"}],
            {"ghost": {"items": []}},
        )

        self.assertIn("(Nothing yet.)", text)
        self.assertIn("'e' is empty.", text)
        self.assertIn("skipped: this widget type", text)
        self.assertIn("data has widget 'ghost'", text)

    def test_long_cards_are_shortened_but_still_count_as_tall(self):
        text = self.render(
            [{"id": "long", "type": "list"}, {"id": "tiny", "type": "markdown"}],
            {"long": {"items": [{"title": f"row {i}"} for i in range(40)]}, "tiny": {"text": "hi"}},
        )

        self.assertIn("... and 28 more, all shown on the page", text)
        self.assertIn("'tiny' is much shorter", text)

    def test_items_with_no_text_are_reported(self):
        text = self.render(
            [{"id": "gaps", "type": "alerts", "width": "full"}],
            {"gaps": {"items": [{"level": "info", "text": "wrong key"}, {"level": "info", "message": "fine"}]}},
        )

        self.assertIn("'gaps' has 1 blank line: no 'message'.", text)

    def test_every_widget_type_renders(self):
        data = {
            "kpi": {"items": [{"label": "a", "value": "1"}]},
            "table": {"columns": ["h1", "h2"], "rows": [["c1", "c2"]]},
            "list": {"items": [{"title": "t"}]},
            "markdown": {"text": "- one"},
            "timeseries": {"series": [{"label": "cpu", "points": [[1, 5], [2, 9]]}]},
            "sources": {"items": [{"title": "src", "url": "https://example.com"}]},
            "alerts": {"items": [{"level": "error", "message": "down"}]},
        }
        widgets = [{"id": kind, "type": kind} for kind in sorted(api.WIDGET_TYPES)]
        widgets[[w["id"] for w in widgets].index("buttons")]["buttons"] = [
            {"id": "b", "label": "Press", "type": "open_chat"}
        ]
        text = self.render(widgets, data)

        for expected in ("a: 1", "h1 | h2", "c1 | c2", "* t", "- one", "from 5 to 9", "src (link)", "down <error>", "[Press]"):
            self.assertIn(expected, text)

        self.assertNotIn("is empty", text)

    def test_stale_data_is_called_out(self):
        self.render([{"id": "m", "type": "markdown", "width": "full"}], {"m": {"text": "x"}})
        old = (datetime.now(timezone.utc) - timedelta(days=3)).isoformat()
        (self.home / "data.json").write_text(json.dumps({"updated_at": old, "widgets": {"m": {"text": "x"}}}))
        text = self.render()

        self.assertIn("updated 3d ago · stale", text)
        self.assertIn("flagged Stale", text)

    def test_a_schema_of_the_wrong_kind_is_an_error_not_a_crash(self):
        (self.home / "schema.json").write_text("[]")

        self.assertIn("ERROR shown on the page: schema.json must be a JSON object", self.render())

    def test_missing_and_broken_homes_say_so(self):
        self.assertIn("No dashboard is shown", self.render())

        (self.home / "schema.json").write_text("{oops")
        self.assertIn("ERROR shown on the page: schema.json is not valid JSON", self.render())


if __name__ == "__main__":
    unittest.main()
