import hashlib
import json
from unittest.mock import patch
import unittest

import report_sources as src
import shared_books as s

HEAD = ",".join(s.FIELDS) + "\n"
ROW = "A.2.vi,Exercise,A.2,8,3,planned,,partial\n"
DIGEST = hashlib.sha256(json.dumps([ROW.split(",")[:5]]).encode()).hexdigest()
REPORT = ("Book · 1 preliminary report\n"
          f"| [#1]({src.BASE}/{src.HUB}/issues/1) | A.2.vi<br>p. 3 | Cites 1.2.3 | — | — |")
A, B = "a"*40, "b"*40


class Books(unittest.TestCase):
    def test_edition_is_checked_before_counting(self):
        self.assertEqual(s.counts(s.ledger(HEAD + ROW, 1, DIGEST))["covered"], 0)
        for text in [ROW * 2, ROW.replace("8,3", "8,4"), ROW.replace("planned", "proved"),
                     ROW.replace("planned", "unknown")]:
            with self.assertRaises(ValueError):
                s.ledger(HEAD + text, 1, DIGEST)

    def test_only_complete_rows_count(self):
        for status in s.LEDGER_STATUSES:
            rows = s.ledger(HEAD + ROW.replace("planned,,", status + ",named,"), 1, DIGEST)
            self.assertEqual(s.counts(rows)["covered"], int(status in ("proved", "reused")))
            self.assertEqual(s.counts(rows)["resolved"],
                             int(status in ("proved", "reused", "refuted", "excluded")))

    def test_numbers_only_in_passages(self):
        known = dict.fromkeys(("A.2.vi", "4.1.13", "7.4.7", "7.4.8", "7.4.9", "1.2.3"))
        self.assertEqual(s.references("A.2.vi(ii) and 7.4.7–9, (4.1.13.1)", known),
                         {"A.2.vi", "7.4.7", "7.4.8", "7.4.9"})
        self.assertEqual(list(s.reports(REPORT, known).values()), [({"A.2.vi"}, None)])
        for invalid in (REPORT + "\n" + REPORT, REPORT.splitlines()[0],
                        REPORT.replace(") |", ")<br>*Auto* |").replace("— | —", "[Human · supported](https://a.b) | —")):
            with self.assertRaises(ValueError):
                s.reports(invalid, known)

    def test_compare_notes_and_fail_on_disagreement(self):
        slug = "rv"
        spec = {slug: ("Riehl–Verity", "riehl-verity", DIGEST)}
        summary = (f"[Riehl–Verity]({s.BASE}/blob/{B}/docs/ledgers/rv.csv) — "
                   "0 proved · 0 reused / 1 (0.00%)")

        def raw(repo, pin, path):
            return (HEAD + (ROW if pin == A else ROW.replace("partial", "pending"))).encode()

        with patch.object(s, "BOOKS", spec), patch.dict(s.LEDGERS, {"riehl-verity": ("", "2025", 1)}):
            _, changes = s.render((B, A), summary, raw)
            self.assertEqual(changes, [["rv", "A.2.vi", "planned", "planned", False, True]])
            with self.assertRaises(ValueError):
                s.render((B, A), summary.replace(B, A), raw)

    def test_history_uses_same_hub_head(self):
        with patch.object(src, "api", return_value=[{"sha": B}, {"sha": A}]), \
             patch.object(src, "mount", side_effect=[B, B, A]) as at:
            self.assertEqual(src.mounts(A, s.REPO), (B, A))
            self.assertEqual(at.call_args_list[0].args, (A, s.REPO))
        with self.assertRaises(ValueError):
            src.revision("main")
