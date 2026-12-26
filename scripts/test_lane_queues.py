import unittest
from datetime import datetime, timedelta, timezone

from lane_queues import collect, pages, render


NOW = datetime(2026, 12, 26, 9, tzinfo=timezone.utc)


def unit(n, *tags, age=None):
    return dict(number=n, state="open" if age is None else "closed", state_reason="completed",
                closed_at=(NOW - timedelta(hours=age or 0)).isoformat(),
                labels=[dict(name=t) for t in ("kind:work-unit", "lane:lean", *tags)])


class Queues(unittest.TestCase):
    def test_reopen_and_windows(self):
        closed = [unit(i, "status:done", age=h) for i, h in enumerate([1, 24, 168, 2], 1)]
        closed.append(unit(5, age=3))
        opened = [unit(4, "status:claimed"), dict(unit(6, "status:ready"), pull_request={})]
        lanes, errors = collect(NOW, lambda path: opened if "state=open" in path else closed)
        self.assertEqual(lanes["lean"], {"day": 1, "week": 2, "claimed": 1})
        self.assertFalse(errors)
        self.assertIn("26 Dec 2026, 15:00 UTC", render(NOW, lanes, errors))

    def test_unknown_is_not_ready(self):
        items = [unit(3947), unit(2, "status:claimed", "status:ready"),
                 unit(3, "lane:core", "status:ready"), unit(4, "status:in-review")]
        lanes, errors = collect(NOW, lambda p: items if "state=open" in p else [])
        self.assertEqual(lanes["lean"], {"check": 2, "in-review": 1})
        self.assertEqual(set(errors), {3947, 2, 3})
        self.assertIn("/issues/3947", render(NOW, lanes, errors))

    def test_bad_page_or_empty_scan_stops(self):
        full = [unit(n) for n in range(1, 101)]
        for bad in (dict(message="Denied"), [unit(1)]):
            with self.assertRaises(ValueError):
                list(pages(lambda p: full if p.endswith("=1") else bad, "issues?q=1"))
        with self.assertRaises(ValueError):
            collect(NOW, lambda p: [])
