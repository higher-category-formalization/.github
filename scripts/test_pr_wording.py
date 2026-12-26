import unittest
import pr_wording as p


class Wording(unittest.TestCase):
    def test_wrapped_group_and_repeated_reference(self):
        calls = []
        def merged(repo, n):
            calls.append((repo, n))
            return "merged"
        found, patch = p.check({"notes.tex": "Open Book\nPR 1616 checks a square.\n"
                                "Open Book PRs~1414 and 1442 provide ingredients.\n",
                                "guide.md": f"[Book #1616]({p.BASE}/{p.BOOK}/pull/1616) proposes a fix."},
                               merged)
        self.assertEqual([n for _, n in calls], [1616, 1414, 1442])
        self.assertEqual([e["number"] for e in found], [1616, 1414, 1442, 1616])
        self.assertIn("+Book PRs~1414 and 1442", patch)
        self.assertNotIn("guide.md", patch)

    def test_closed_and_mixed_cases_need_review(self):
        cases = {"notes.tex": "open Book PRs 1, 2 and 3. Book PR 4 reports a failure, still open.\n",
                 "guide.md": f"[Core]({p.BASE}/rzk-lean-core/pull/5) reports a test; open, unmounted."}
        hits, patch = p.check(cases, lambda repo, n: "open" if n == 1 else "closed")
        self.assertEqual([x["number"] for x in hits], [2, 3, 4, 5])
        self.assertEqual(patch, "")

    def test_no_trigger_from_unrelated_text(self):
        hits, patch = p.check({"notes.tex": "Book PR 3 uses open sets.\nOpen covers occur in Book PR 4.\n",
                               "guide.md": f"Open [PR]({p.BASE}/other/pull/2)"}, lambda *_: self.fail())
        self.assertFalse(hits or patch)
