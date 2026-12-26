import unittest

import findings_sync as sync
import htt_refutations as h
from test_htt_refutations import ONE, TWO, row, sample, LEDGER


class EditorialChecks(unittest.TestCase):
    def test_missing_reports_and_changes(self):
        old = sample(row(1, ONE))
        current = sample(row(1, ONE), row(2, TWO), ledger=LEDGER.replace("Fixed", "Repair"))
        current.reports[next(iter(current.by_ref[TWO]))]["report"] = "Paper counterexample"
        text, data = sync.report(current, h.changes(old, current), r"\entry{Lemma}{\#1, \#17}",
                                 {"htt": row(1, ONE) + "\n" + row(2, TWO)}, False)
        self.assertIn("PDF text differs", text)
        self.assertEqual(data["guides_only"], {"htt": [2]})
        self.assertEqual(data["tex_only"], [17])
        self.assertEqual(len(data["unmatched"]), 1)
        self.assertIn("lean_declarations", data["flags"][TWO])
        self.assertIn("informal wording", str(data["flags"]))

    def test_tex_and_pdf_limits(self):
        self.assertEqual(sync.normalize(b"E-\nvaluation"), sync.normalize(b"Eval-\nuation"))
        self.assertNotEqual(sync.normalize(b"m -\n k"), sync.normalize(b"m k"))
        self.assertEqual(sync.pdf_ids("\\entry{A}{\\#23}\nSee \\#42"), {23})
        with self.assertRaises(ValueError):
            sync.pdf_ids("\\entry{Unlinked}{}")

    def test_only_exact_pins(self):
        commits = [{"sha": "a" * 40}, {"sha": "b" * 40}]
        def get(path):
            if path.startswith("commits"):
                return commits
            return {"type": "submodule", "sha": path.split("=")[1]}
        self.assertEqual(sync.book_pair(get), [c["sha"] for c in commits])
        commits[1]["sha"] = "main"
        with self.assertRaises(ValueError):
            sync.book_pair(get)
