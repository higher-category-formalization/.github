import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import findings as f
import propose_findings as bot

PAGE = f"Intro\n{f.START}\n{f.END}\nNotes\n"


def item(title, number=1):
    return dict(number=number, title=title, state="closed", labels=[{"name": "source:erratum"}],
                repository_url=f"https://api.github.com/repos/{f.ORG}/{f.HUB}")


class IndexTests(unittest.TestCase):
    def test_idempotence_safety_and_evidence(self):
        rows = {(f.HUB, 625): item("Counterexample"), ("another", 625): item("Missing hypothesis"),
                (f.HUB, 89): item("Rzk bug | `x`\n<!-- findings:end --> [bad](url)")}
        result = f.render(PAGE, rows)
        self.assertEqual(result, f.render(result, dict(reversed(list(rows.items())))))
        self.assertTrue(result.startswith("Intro\n"))
        self.assertTrue(result.endswith("Notes\n"))
        self.assertEqual(result.count("Lean checked"), 1)
        self.assertEqual(result.count("Unverified"), 2)
        self.assertIn("Rzk checker", result)
        self.assertIn("Assumptions", result)
        self.assertTrue(all(line.count("|") == 5 for line in result.splitlines() if line.startswith("|")))

    def test_guardrails(self):
        for page in ("", PAGE * 2, f.END + f.START):
            with self.assertRaises(ValueError):
                f.render(page, {})
        with self.assertRaises(RuntimeError):
            f.render(PAGE, {})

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


class ProposalTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.page = Path(temp.name) / "FINDINGS.md"
        self.page.write_text(PAGE)
        self.rows = {(f.HUB, 7): item("Counterexample")}
        self.pr = dict(number=8, head=dict(ref=bot.PREFIX + "abc", repo=dict(full_name=bot.REPO)),
                       requested_reviewers=[])
        self.api = self.enterContext(patch.object(bot, "api"))
        self.git = self.enterContext(patch.object(bot, "git", return_value=""))
        self.enterContext(patch.object(bot, "PAGE", self.page))
        self.enterContext(patch.object(bot, "collect", return_value=self.rows))

    def test_no_change(self):
        self.page.write_text(f.render(PAGE, self.rows))
        self.api.return_value = []
        bot.propose()
        self.git.assert_not_called()
        self.assertEqual(self.api.call_count, 1)

    def test_create_and_request(self):
        self.api.side_effect = [[], [], self.pr, [], {}]
        bot.propose()
        self.assertEqual(self.api.call_args_list[2].kwargs["base"], "main")
        self.assertTrue(self.api.call_args_list[2].kwargs["head"].startswith(bot.PREFIX))
        self.api.assert_called_with("pulls/8/requested_reviewers", reviewers=["kotonagusi"])
        self.assertEqual(sum(c.args[0] == "push" for c in self.git.call_args_list), 1)

    def test_recover_missing_request(self):
        self.api.side_effect = [[self.pr], [], {}]
        bot.propose()
        self.api.assert_called_with("pulls/8/requested_reviewers", reviewers=["kotonagusi"])
        self.git.assert_not_called()

    def test_no_repeat_after_review(self):
        self.api.side_effect = [[self.pr], [{"user": {"login": "kotonagusi"}}]]
        bot.propose()
        self.git.assert_not_called()

    def test_review_pending(self):
        self.pr["requested_reviewers"] = [{"login": "kotonagusi"}]
        self.api.side_effect = [[self.pr]]
        bot.propose()
        self.git.assert_not_called()

    def test_closed_proposal(self):
        self.api.side_effect = [[], [self.pr]]
        bot.propose()
        self.git.assert_not_called()
