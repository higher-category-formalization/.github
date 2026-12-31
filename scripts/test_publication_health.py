import io
import tarfile
import unittest
from datetime import datetime, timezone
from unittest.mock import patch

import publication_health as h

NOW = datetime(2026, 12, 26, 16, tzinfo=timezone.utc)
GOOD = dict(head_branch="main", event="schedule", status="completed", conclusion="success",
            id=7, created_at="2026-12-26T13:00:00Z")


class PublicationHealth(unittest.TestCase):
    def test_schedules(self):
        self.assertEqual(h.schedule("  - cron: '17 */6 * * *'"), 6)
        self.assertEqual(h.schedule("  - cron: '17 0 * * *'"), 24)
        with self.assertRaises(ValueError):
            h.schedule("  - cron: '17 0 * * 0'")
        for bad in (dict(event="push"), dict(head_branch="docs"), dict(status="queued"),
                    dict(conclusion="failure"), dict(created_at="2026-12-24T16:00:00Z")):
            self.assertTrue(h.workflow_state(6, "active", [dict(GOOD, **bad)], NOW)[1])
        self.assertFalse(h.workflow_state(6, "active", [GOOD], NOW)[1])
        self.assertTrue(h.workflow_state(6, "disabled", [GOOD], NOW)[1])

    def test_unmerged_or_missing_file_is_distinct_from_a_timer(self):
        def registry(repo, path):
            self.assertEqual(path, "actions/workflows?per_page=100")
            return {"workflows": [], "total_count": 0}
        jobs = list(h.workflows(NOW, registry))
        self.assertGreater(len(jobs), 1)
        self.assertIn("Disabled or missing", [status for _, status, warn in jobs if warn])

    def test_current_guides(self):
        pages, total = h.guide_counts()
        self.assertEqual(pages, 10)
        self.assertGreater(total, 0)

    @patch("publication_health.c.read_rows")
    def test_pin_and_both_chart_labels_are_required(self, rows):
        rows.return_value = {i: dict(status=s) for i,s in enumerate(("proved","reused","refuted","planned"))}
        pin = "3"*40
        progress = ("## Higher Topos Theory in Lean\n**75.0%** · 3 / 4 items resolved\n"
                    f"]({h.c.BASE}/{h.c.BOOK}/blob/{pin}/docs/ledger.csv) "
                    "1 proved · 1 reused · 1 refuted **50.0%** (2 / 4) ](htt.svg)")
        svg = '<text font-weight="bold">75.0%</text><text>Lean proof coverage 50.0%</text>'
        def match(src, file):
            return h.book_status("htt", pin, "", src, file)[1]
        self.assertTrue(match(progress, svg))
        self.assertFalse(match(progress.replace(pin, "4"*40), svg))
        self.assertFalse(match(progress.replace("1 refuted", "0 refuted"), svg))
        self.assertFalse(match(progress, svg.replace("75.0", "27.0")))
        self.assertFalse(match(progress, svg.replace("50.0", "27.0")))
        self.assertFalse(match(progress.replace("3 / 4", "4 / 4"), svg))

    def test_ha_checked_against_pinned_archive(self):
        pin = "a"*40
        data = io.BytesIO()
        with tarfile.open(fileobj=data, mode="w:gz") as archive:
            def add(path, content):
                info = tarfile.TarInfo(f"higher-algebra-{pin}/{path}")
                info.size = len(content)
                archive.addfile(info, io.BytesIO(content))

            add("catalog/items.csv", b"ref\n1\n2\n3\n4\n")
            add("metadata/1.json", b'{"ref":"1","state":"linked"}')
            add("metadata/2.json", b'{"ref":"2","state":"verified"}')
            add("metadata/3.json", b'{"ref":"3","state":"reviewed"}')
        counts = h.ha_counts(pin, data.getvalue())
        self.assertEqual(counts, (3, 1, 4))
        with self.assertRaises(ValueError):
            h.ha_counts("b"*40, data.getvalue())
        common = (f"]({h.c.BASE}/higher-algebra/blob/{pin}/catalog/items.csv) "
                  "**75.0%** · 3 / 4 items reviewed\n**25.0%** · 1 / 4 verified")
        page = "## Higher Algebra in Lean\n" + common + " ](ha.svg)"
        readme = ("<!-- formalization-progress:start -->" + common +
                  " ](okf/generated/ha.svg)<!-- formalization-progress:end -->")
        chart = '<text font-weight="bold">75.0%</text><text font-weight="bold">25.0%</text>'
        self.assertTrue(h.ha_status(pin, counts, readme, page, chart)[1])
        for source in (readme, page, chart):
            parts = [s.replace("25.0%", "75.0%") if s == source else s for s in (readme, page, chart)]
            self.assertFalse(h.ha_status(pin, counts, *parts)[1])
