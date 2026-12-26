import unittest

import htt_refutations as h

REPO = "synthetic-and-analytic-higher-categories"
ONE, TWO, TEN = "1.1.1.1", "1.1.1.2", "1.1.1.10"
LEDGER = ",".join(h.FIELDS) + """
1.1.1.1,Lemma,1.1.1,24,6,refuted,,"See #19,
Examples/Test.lean"
1.1.1.2,Lemma,1.1.1,24,6,refuted,Fixed | Other,See #19
1.1.1.10,Lemma,1.1.1,25,7,refuted,,See #18
"""
HUMAN = f"[Human · partial]({h.BASE}{REPO}/issues/18#issuecomment-6)"


def row(number, passage, checks="—", repo=REPO, auto=""):
    link = f"[#{number}]({h.BASE}{repo}/issues/{number})"
    return f"| {link}{auto} | {passage}<br>IAS p. 6 | See {TEN} | {checks} | — |"


def sample(*reports, ledger=LEDGER, blobs=None):
    header = f"Jacob Lurie · IAS edition of April 9, 2017 · {len(reports)} preliminary reports"
    return h.snapshot("book", "guide", ledger, "\n".join([header, *reports]), blobs or {})


class RefutationsTest(unittest.TestCase):
    def test_shared_report_keeps_only_the_explicit_reedy_items(self):
        all_refs = {f"A.2.9.{i}" for i in range(1, 30)}
        expected = {f"A.2.9.{i}" for i in (14, 15, 16, 17, 19, 20, 22, 23, 26)}
        title = "A.2.9.14–17, .19–20, .22(ii), .23, .26<br>IAS pp. 837–842, 845, 847"
        self.assertEqual(h.passages(title, all_refs), expected)
        self.assertEqual(h.passages("Lemmas 5.5.4.3–4", {"5.5.4.3", "5.5.4.4"}),
                         {"5.5.4.3", "5.5.4.4"})

    def test_do_not_join_on_other_numbers_or_work_issues(self):
        data = sample(row(18, ONE), row(19, f"Before Prop. {TWO}"), row(20, "§1.1.1"))
        result = h.build(data)
        self.assertEqual(result["unmatched"], [TWO, TEN])
        self.assertEqual(result["counts"]["associations"], 1)
        self.assertEqual(h.passages(f"[{TEN}](https://example.org/{ONE})", data.rows), {TEN})
        self.assertEqual(h.passages(f"After Lemma {ONE}", data.rows), set())

    def test_match_per_report_and_keep_checks_out_of_ledger_items(self):
        data = sample(row(18, f"{ONE}–{TWO}", HUMAN),
                      row(18, ONE, repo="other", auto="<br>*Auto*"), row(19, ONE))
        result = h.build(data)
        self.assertEqual(result["counts"], dict(refuted=3, matched=2, reports=3, associations=4))
        url = f"{h.BASE}{REPO}/issues/18"
        self.assertEqual(result["shared_reports"], [url])
        self.assertEqual(result["multiple_reports"], [ONE])
        self.assertEqual(result["reports"][url]["checks"], HUMAN)
        self.assertNotIn("checks", result["items"][ONE])
        self.assertEqual(result["items"][TWO]["declaration_count"], 2)
        self.assertTrue(result["items"][TWO]["ledger"].endswith("?plain=1#L4"))
        self.assertTrue(result["reports"][url]["guide"].endswith("?plain=1#L2"))

    def test_only_return_refuted_subset(self):
        data = sample(row(18, ONE+"–2"), ledger=LEDGER.replace("refuted", "planned", 1))
        result = h.build(data)
        self.assertNotIn(ONE, result["items"])
        self.assertEqual(result["shared_reports"], [])
        self.assertEqual(result["counts"]["matched"], 1)

    def test_ambiguous_inputs(self):
        for passage in (f"{TWO}–1", f"{ONE}–2.1.1.1", f"{ONE}–3", "3.3.3.3"):
            with self.subTest(passage=passage), self.assertRaises(ValueError):
                sample(row(18, passage))
        for invalid in (LEDGER.replace(TWO, ONE), LEDGER.replace(",6,", ",", 1),
                        LEDGER.replace("refuted", "fixed"), LEDGER + "\n"):
            with self.assertRaises(ValueError):
                sample(ledger=invalid)
        with self.assertRaises(ValueError):
            sample(row(18, ONE), row(18, TWO))
        with self.assertRaises(ValueError):
            sample(row(18, ONE, HUMAN, auto="<br>*Auto*"))
        with self.assertRaises(ValueError):
            h.read_guide("Jacob Lurie · IAS edition of April 9, 2017 · 1 preliminary report", {})

    def test_other_edition_is_out_of_scope(self):
        with self.assertRaises(ValueError):
            h.read_guide("Jacob Lurie · IAS edition of April 9, 2024 · 0 preliminary reports", {})

    def test_file_change_without_ledger_change_and_missing_local_path(self):
        original = sample(blobs={"Examples/Test.lean": "abc"})
        self.assertEqual(h.build(original)["items"][ONE]["declaration_count"], 0)
        for blobs in ({}, {"Examples/Test.lean": "def"}):
            edits = h.changes(original, sample(blobs=blobs))["recheck"]
            self.assertEqual(edits[ONE]["changed"], ["files"])
        self.assertIsNone(h.build(sample())["items"][ONE]["files"]["Examples/Test.lean"])

    def test_diffs_ignore_line_moves_but_include_checks_and_guide_edits(self):
        first = sample(row(18, ONE))
        reordered = sample(row(19, "§1.1.1"), row(18, ONE))
        self.assertEqual(h.changes(first, reordered)["recheck"], {})
        new = sample(row(18, ONE, HUMAN).replace("See", "Compare"))
        self.assertEqual(h.changes(first, new)["recheck"][ONE]["changed"], ["report", "checks"])
        removed = h.changes(first, sample())["recheck"][ONE]
        self.assertEqual(removed["removed"], [f"{h.BASE}{REPO}/issues/18"])

    def test_change_of_status_does_not_invent_a_changed_report(self):
        first = sample(row(18, ONE))
        updated = sample(row(18, ONE), ledger=LEDGER.replace("refuted", "planned", 1))
        self.assertEqual(h.changes(first, updated)["recheck"][ONE]["changed"], ["status"])
        self.assertEqual(h.changes(updated, first)["recheck"][ONE]["after"], "refuted")
        with self.assertRaises(ValueError):
            h.changes(first, sample(ledger=LEDGER.replace(",24,6,", ",25,7,")))
        with self.assertRaises(ValueError):
            h.changes(first, sample(ledger=LEDGER.replace(TEN, "1.1.1.11")))
