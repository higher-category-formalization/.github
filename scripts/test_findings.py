import json
import unittest
from unittest.mock import patch

import findings as f


def item(title, number=1):
    return dict(number=number, title=title, state="closed", labels=[{"name": "source:erratum"}],
                repository_url=f"https://api.github.com/repos/{f.ORG}/{f.HUB}")


class IndexTests(unittest.TestCase):
    def test_transcript_only_reports_are_excluded_by_repository_and_number(self):
        rows = {(f.HUB, n): item("Source correction", n) for n in (312, 1037, 1499)}
        rows["another", 312] = item("Source correction", 312)
        result = f.render(rows)
        self.assertNotIn(f"/{f.HUB}/issues/", result)
        self.assertIn("/another/issues/312", result)

    def test_idempotence_safety_and_disclaimer(self):
        rows = {(f.HUB, 625): item("Counterexample"), ("another", 625): item("Missing hypothesis"),
                (f.HUB, 89): item("Rzk bug | `x`\n<!-- findings:end --> [bad](url)")}
        result = f.render(rows)
        self.assertEqual(result, f.render(dict(reversed(list(rows.items())))))
        self.assertIn("Preliminary reports", result.split("| Issue")[0])
        self.assertIn("https://github.com/higher-category-formalization/.github/blob/main/profile/finding/findings.pdf", result.split("| Issue")[0])
        self.assertNotIn("Lean checked", result)
        self.assertNotIn("Evidence", result)
        self.assertEqual(result.count("/issues/625"), 2)
        self.assertIn("Rzk checker", result)
        self.assertIn("Assumptions", result)
        self.assertTrue(all(line.count("|") == 6 for line in result.splitlines() if line.startswith("|")))

    def test_evidence_is_scoped_to_the_guide_issue(self):
        rows = {(f.HUB, 355): item("Source correction"), ("other", 355): item("Source correction"),
                ("other", 77): item("HTT Lemma 2.1.2.10 source correction")}
        result = f.render(rows)
        line = next(s for s in result.splitlines() if s.startswith("| [Hub #355]"))
        self.assertIn("IAS p. 65", line)
        self.assertNotIn("PDF", line)
        for check in ("Machine", "Independent", "Human · supported"):
            self.assertIn(f"[{check}](", line)
        self.assertTrue(all(s.endswith("| — | — |") for s in result.splitlines() if s.startswith("| [other ")))

    def test_only_documented_human_outcomes_count(self):
        self.assertIsNone(f.human_outcome("[Independent](https://example.org/review)", "—"))
        for outcome in f.OUTCOMES:
            check = f"[Human · {outcome}](https://example.org/source)"
            self.assertEqual(f.human_outcome(check, "—"), outcome)
            self.assertEqual(f.human_outcome(check, "Reviewer"), outcome)
        for invalid in ("[Human · approved](https://example.org)", "Human · supported", check+"<br>"+check):
            with self.assertRaises(ValueError):
                f.human_outcome(invalid, "—")
        with self.assertRaises(ValueError):
            f.human_outcome("—", "Reviewer")

    def test_guardrails(self):
        with self.assertRaises(RuntimeError):
            f.render({})

    @patch("findings.subprocess.check_output")
    def test_pagination_and_incomplete_search(self, call):
        def response(numbers, incomplete=False):
            return json.dumps(dict(items=[item("Test", n) for n in numbers], total_count=101,
                                   incomplete_results=incomplete))
        call.side_effect = [response(range(100)), response([100]), response([], True)]
        self.assertEqual(len(f.search("test")), 101)
        self.assertIn("page=2", call.call_args_list[1].args[0][2])
        with self.assertRaises(RuntimeError):
            f.search("test")

    @patch("findings.search", return_value={(f.HUB, 12): item("Counterexample")})
    def test_overlapping_queries(self, search):
        self.assertEqual(len(f.collect()), 1)
        self.assertGreater(search.call_count, 1)
