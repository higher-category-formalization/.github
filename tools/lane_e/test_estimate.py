import unittest
from collections import defaultdict
from unittest.mock import Mock, patch

import estimate as e

A, B, C = "a"*40, "b"*40, "c"*40
REF = "1.1.1.1"


def row(status, note="evidence"):
    return dict(status=status, notes=note)


def project(proposed, holds=None, extra=None, status="planned"):
    reasons = defaultdict(list, holds or {})
    parents = {k: set((extra or {}).get(k, [])) for k in proposed}
    return e.summarize({REF: row(status)}, {k: {REF: r} for k, r in proposed.items()}, reasons, parents)


class Planning(unittest.TestCase):
    def test_count_reference_once(self):
        ready, _, gains, _ = project({1: row("proved"), 2: row("proved")}, extra={2: [1]})
        self.assertEqual(ready, {1, 2})
        self.assertEqual(gains, {REF})

    def test_draft_and_blocked_descendants(self):
        ready, _, gains, _ = project({1: row("reused"), 2: row("reused"), 3: row("reused")},
                                     {1: ["draft"]}, {2: [1], 3: [2]})
        self.assertFalse(ready or gains)
        self.assertFalse(project({1: row("proved")}, extra={1: [99]})[0])

    def test_conflicting_changes_and_cycles(self):
        self.assertFalse(project({1: row("proved"), 2: row("proved", "another scope")})[0])
        self.assertFalse(project({1: row("proved"), 2: row("proved")}, extra={1: [2], 2: [1]})[0])

    def test_refutation_and_regression(self):
        self.assertEqual(project({1: row("refuted")})[2:], (set(), set()))
        self.assertEqual(project({1: row("refuted")}, status="reused")[2:], (set(), {REF}))
        self.assertEqual(project({1: row("reused")}, status="proved")[2:], (set(), set()))

    def test_unique_proposal_can_remain_when_duplicate_is_draft(self):
        self.assertEqual(project({1: row("proved"), 2: row("proved")}, {1: ["draft"]})[0], {2})

    def test_review_and_handoff_revisions(self):
        pr = f"{e.PUBLIC}/{e.BOOK}/pull/21"
        review = pr + "#pullrequestreview-123"
        handoff = f"{e.PUBLIC}/{e.HUB}/issues/1#issuecomment-888"
        record = dict(base=A, head=B, confirmed=True, parents=[], reviewed=B,
                      review=review, handoff=handoff)
        p = Mock()
        p.changes.return_value = []
        messages = {review: dict(body=pr, commit_id=B), handoff: dict(body=pr + " " + B)}
        live = dict(head={"sha": B}, draft=False, mergeable=True, mergeable_state="clean", state="open")
        with patch.object(e, "evidence", side_effect=messages.get), patch.object(e, "api", return_value=live):
            self.assertEqual(e.check_record(p, A, 21, B, record, set()), [])
            for change in [dict(base=C), dict(reviewed=C), dict(confirmed=False), dict(handoff="")]:
                self.assertTrue(e.check_record(p, A, 21, B, {**record, **change}, set()))
            self.assertTrue(e.check_record(p, A, 21, B, record, {19}))
            live["mergeable"] = None
            self.assertTrue(e.check_record(p, A, 21, B, record, set()))
            live["mergeable"] = True
            messages[handoff]["body"] = pr + "2 " + B
            self.assertTrue(e.check_record(p, A, 21, B, record, set()))

    def test_no_fetch_outside_public_pr_or_hub(self):
        with patch.object(e, "api") as get, self.assertRaises(ValueError):
            e.evidence("https://example.org/whatever")
        get.assert_not_called()

    def test_incomplete_manifest_rejected(self):
        with patch.object(e, "evidence", return_value={"body": "52 heads"}), self.assertRaises(ValueError):
            e.freeze(Mock(), "link", B)

    def test_retrospective_separates_inconsistent_records(self):
        tree = "d"*40
        text = (f"Book base `{A}`, candidate `{B}`, tree `{tree}`\n"
                f"<summary>1 exact heads, parents first</summary>\n"
                f"- [Book 1]({e.PUBLIC}/{e.BOOK}/pull/1) `{B}`\n</details>")
        p = Mock()
        p.git.side_effect = [tree, A, A, B, B]
        identity = {k: "" for k in ["ref", "kind", "subsection", "pdf_page", "printed_page"]}
        def state(status):
            return {REF: {**identity, "status": status}}
        with patch.object(e, "evidence", return_value={"body": text}), \
             patch.object(e, "population", side_effect=[state("planned"), state("proved"), state("planned")]):
            result = "\n".join(e.freeze(p, "link", C))
        self.assertIn("coverage disagreements 1", result)
        self.assertIn("different ledger rows 1", result)

    def test_invalid_parent_order(self):
        tree = "d"*40
        text = (f"Book base `{A}`, candidate `{B}`, tree `{tree}`\n"
                f"<summary>2 exact heads, parents first</summary>\n"
                f"- [Book 1]({e.PUBLIC}/{e.BOOK}/pull/1) `{B}`\n"
                f"- [Book 2]({e.PUBLIC}/{e.BOOK}/pull/2) `{C}`\n</details>")
        p = Mock()
        p.git.side_effect = [tree, A, A, B + "\n" + C, B + "\n" + C]
        with patch.object(e, "evidence", return_value={"body": text}):
            with self.assertRaisesRegex(ValueError, "descendant"):
                e.freeze(p, "link", C)
