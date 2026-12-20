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
        self.assertIn("All reports on this page are unverified", result.split("| Issue")[0])
        self.assertIn("https://github.com/higher-category-formalization/.github/blob/main/profile/finding/findings.pdf", result.split("| Issue")[0])
        self.assertNotIn("Lean checked", result)
        self.assertNotIn("Evidence", result)
        self.assertEqual(result.count("/issues/625"), 2)
        self.assertIn("Rzk checker", result)
        self.assertIn("Assumptions", result)
        self.assertTrue(all(line.count("|") == 4 for line in result.splitlines() if line.startswith("|")))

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
