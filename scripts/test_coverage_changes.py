import csv
import hashlib
import io
import unittest

import coverage_changes as coverage


def rows(*lines):
    text = ",".join(coverage.FIELDS) + "\n" + "\n".join(lines)
    data = text.encode()
    return coverage.ledger(data, hashlib.sha256(data).hexdigest())


class CoverageChangesTest(unittest.TestCase):
    def test_refutations_reuse_and_losses(self):
        old = rows("1,Lemma,1,4,2,planned,,", "2,Theorem,1,5,3,planned,,",
                   "3,Definition,1,6,4,proved,f,")
        new = rows("3,Definition,1,6,4,blocked,f,needs work",
                   "2,Theorem,1,5,3,reused,g,", "1,Lemma,1,4,2,refuted,,example")
        delta = coverage.differences(old, new)
        report = coverage.summary(old, new, delta)
        self.assertIn("1 newly covered", report)
        self.assertIn("**1 (33.3%)** | **1 (33.3%)**", report)
        self.assertIn("| Refuted | 0 | 1 | +1 |", report)
        self.assertEqual([row[0] for row in delta], ["1", "2", "3"])

    def test_keep_edits_at_the_same_status(self):
        old = rows("1,Lemma,1,5,3,proved,f,", "2,Remark,1,6,4,refuted,,",
                   "3,Example,1,7,5,planned,,")
        new = rows("1,Lemma,1,5,3,proved,g,", '2,Remark,1,6,4,refuted,,"a,b"',
                   "3,Example,1,7,5,planned,,")
        changes = coverage.csv_text(coverage.differences(old, new))
        data = list(csv.DictReader(io.StringIO(changes)))
        self.assertEqual([row["declarations_changed"] for row in data], ["yes", "no"])
        self.assertEqual([row["notes_changed"] for row in data], ["no", "yes"])

    def test_reject_wrong_revision_and_bad_rows(self):
        with self.assertRaisesRegex(ValueError, "Wrong input"):
            coverage.ledger(b"edited", coverage.PILOT)
        entry = "1,Lemma,1,5,3,proved,f,"
        for bad in (entry, "2,Lemma,1,5,3,done,f,", "3,Lemma,1,5,3,proved,f"):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                rows(entry, bad)

    def test_no_silent_changes_of_scope(self):
        old = rows("1,Lemma,1,5,3,proved,f,")
        for changed in ("2,Lemma,1,5,3,proved,f,", "1,Lemma,1,5,4,proved,f,",
                        "1,Theorem,1,5,3,proved,f,"):
            with self.subTest(changed=changed), self.assertRaises(ValueError):
                coverage.differences(old, rows(changed))
