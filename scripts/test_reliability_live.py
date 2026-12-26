import unittest

import reliability_live as r


HEAD = "ref,kind,subsection,pdf_page,printed_page,status,lean_declarations,notes\n"
ROW = "1.1.1.4,Example,1.1.1,23,3,planned,,open\n"
GUIDE = "Jacob Lurie · IAS edition of April 9, 2017 (printed page numbers) · 1 preliminary report\n"
ENTRY = f"| [#1]({r.audit.HUB}/issues/1) | 2 | report | — | — |\n"


class Updates(unittest.TestCase):
    def test_parse_within_htt_only(self):
        doc = ("## Higher Topos Theory in Lean\n**100.0%** (1,000 / 1,000)\n"
               f"997 proved · 3 reused · 0 refuted · 0 blocked\n[ledger]({r.BOOK}/blob/{'a'*40}/docs/ledger.csv)\n"
               "## Other\n**50.0%** (2 / 4)\n")
        self.assertEqual(r.pin(doc), ("a"*40, (1000, 1000, 997, 3, 0)))
        for bad in [doc.replace("a"*40, "main"), doc + doc]:
            with self.assertRaises(ValueError):
                r.pin(bad)

    def test_same_status_edit_and_refutation(self):
        base = r.ledger(HEAD + ROW)
        old = r.ledger(HEAD + ROW.replace("open", "unknown"))
        self.assertEqual(r.compare(old, base, (0, 1, 0, 0, 0))[0][-2:], ("no", "yes"))
        new = r.ledger(HEAD + ROW.replace("planned,,", "refuted,witness,"))
        self.assertEqual(r.compare(base, new, (0, 1, 0, 0, 1))[0][3:],
                         ("planned", "refuted", "yes", "no"))
        with self.assertRaises(ValueError):
            r.compare(base, new, (1, 1, 1, 0, 0))

    def test_population_or_edition_change(self):
        base = r.ledger(HEAD + ROW)
        for other in (ROW.replace(",3,", ",4,"), ROW.replace("1.1.1.4", "1.1.1.5")):
            with self.assertRaises(ValueError):
                r.compare(base, r.ledger(HEAD + other), (0, 1, 0, 0, 0))
        for bad in (ROW * 2, ROW.replace("planned", "maybe")):
            with self.assertRaises(ValueError):
                r.ledger(HEAD + bad)

    def test_overlapping_checks_without_public_credit(self):
        row = ENTRY.replace("— | —", "[Machine](https://example.org/m)<br>[Human · disputed](https://example.org/h) | —")
        counts = r.evidence(GUIDE + row)
        for category in ("Reports", "Any check", "Human", "Machine", "disputed"):
            self.assertEqual(counts[category], 1)
        self.assertEqual(counts["supported"], 0)
        for bad in (GUIDE, GUIDE + row * 2, GUIDE + row.replace("[#1]", "[#1] *Auto*")):
            with self.assertRaises(ValueError):
                r.evidence(bad)

    def test_explicit_assumption_change(self):
        text = "@[expose] def P (A : Prop) : Prop :=\n  A\n\n"
        self.assertEqual(r.excerpt(text + "def Q := True", "P"), (1, 2, text.strip()))
        self.assertNotEqual(r.excerpt(text, "P")[2], r.excerpt(text.replace("  A", "  True"), "P")[2])
        self.assertIsNone(r.excerpt(text * 2, "P"))
        self.assertIsNone(r.excerpt(text, "Q"))
