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
        result = f.render_issues(rows)
        self.assertNotIn(f"/{f.HUB}/issues/", result)
        self.assertIn("/another/issues/312", result)

    def test_idempotence_safety_and_disclaimer(self):
        rows = {(f.HUB, 625): item("Counterexample"), ("another", 625): item("Missing hypothesis"),
                (f.HUB, 89): item("Rzk bug | `x`\n<!-- findings:end --> [bad](url)")}
        result = f.render_issues(rows)
        self.assertEqual(result, f.render_issues(dict(reversed(list(rows.items())))))
        self.assertIn("titles and labels", result.split("| Issue")[0])
        self.assertIn("does not confirm a report", result.split("| Issue")[0])
        self.assertNotIn("Lean checked", result)
        self.assertNotIn("Evidence", result)
        self.assertEqual(result.count("/issues/625"), 2)
        self.assertIn("Rzk checker", result)
        self.assertIn("Assumptions", result)
        self.assertTrue(all(line.count("|") == 6 for line in result.splitlines() if line.startswith("|")))

    def test_both_overviews_lead_to_the_same_guides_and_counts(self):
        guide = f.GUIDE.read_text(encoding="utf-8")
        en, ja = f.overview(guide), f.overview(guide, japanese=True)
        self.assertIn("[日本語](FINDINGS.ja.md)", en)
        self.assertIn("[English](FINDINGS.md)", ja)
        self.assertIn("preliminary reports", en)
        self.assertIn("調査段階の報告", ja)
        self.assertIn("https://github.com/higher-category-formalization/.github/blob/main/profile/finding/findings.pdf", en)
        entries = list(f.guide_rows(guide))
        total = sum(e.slug == "htt" for e in entries)
        checked = sum(e.slug == "htt" and e.outcome is not None for e in entries)
        self.assertIn(f"{checked} of {total} HTT reports", en)
        self.assertIn(f"{total}件のうち{checked}件", ja)
        for page in (en, ja):
            self.assertNotIn("Automatic issue search", page)
            self.assertNotIn("/issues/", page)
            self.assertIn("(FINDINGS-ISSUES.md)", page.splitlines()[-1])
            for slug in (*f.SOURCES, *f.IMPLEMENTATIONS):
                rows = [r for r in page.splitlines() if f"](finding/{slug}.md)" in r]
                self.assertEqual(len(rows), 1)
                self.assertEqual(int(rows[0].split("|")[-2]), sum(e.slug == slug for e in entries))

    def test_overviews_reflect_changes_to_outcomes_in_both_languages(self):
        guide = f.GUIDE.read_text(encoding="utf-8")
        row = next(line for line in guide.splitlines() if "[Human · " in line and "IAS p" in line)
        for outcome, translation in (("partial", "一部を支持"), ("disputed", "異議あり"),
                                     ("inconclusive", "判断保留"), ("supported", "指摘を支持")):
            checks = row.split(" | ")[-2]
            changed = row.replace(checks, f"[Human · {outcome}](https://example.org/read)")
            text = "## Source texts\n### Jacob Lurie — Higher Topos Theory\n" + changed
            self.assertIn(f"1 {outcome}", f.overview(text))
            self.assertIn(f"「{translation}」1件", f.overview(text, japanese=True))

    def test_evidence_is_scoped_to_the_guide_issue(self):
        rows = {(f.HUB, 355): item("Source correction"), ("other", 355): item("Source correction"),
                ("other", 77): item("HTT Lemma 2.1.2.10 source correction")}
        result = f.render_issues(rows)
        line = next(s for s in result.splitlines() if s.startswith("| [Hub #355]"))
        self.assertIn("IAS p. 65", line)
        self.assertNotIn("PDF", line)
        for check in ("Machine", "Independent", "Human · supported"):
            self.assertIn(f"[{check}](", line)
        self.assertTrue(all(s.endswith("| — | — |") for s in result.splitlines() if s.startswith("| [other ")))

    def test_guides_preserve_all_issue_and_credit_cells(self):
        guide = f.GUIDE.read_text(encoding="utf-8")
        pages = f.render_pages(guide)
        self.assertEqual(set(pages), {*f.SOURCES, *f.IMPLEMENTATIONS})

        def reports(text):
            rows = (s.strip("| ").split(" | ") for s in text.splitlines() if s.startswith("| [#"))
            return sorted((cells[0], cells[-2], cells[-1]) for cells in rows)
        self.assertEqual(reports(guide), reports("\n".join(pages.values())))
        for page in pages.values():
            self.assertIn("#reading-the-checks", page)
            self.assertIn("../FINDINGS.ja.md", page)
            self.assertNotIn("Latest search matches", page)
            self.assertNotIn("#automatic-issue-search", page)
            self.assertNotIn("<details>", page)
            self.assertTrue(all(s.count("|") == 6 for s in page.splitlines() if s.startswith("|")))
        self.assertIn("[#1421]", pages["papers"])
        self.assertIn("[#1535]", pages["synthetic-category-theory"])
        self.assertIn("[#1908]", pages["cisinski"])
        self.assertIn("[#4215]", pages["riehl-verity"])
        self.assertIn("](lean-htt.md)", pages["htt"])
        self.assertIn("](htt.md#section-21)", pages["lean-htt"])
        self.assertIn("## Code references", pages["rzk-mrsk"])
        self.assertIn("[huber-valuation]:", pages["htt"])

    def test_issue_index_links_to_code_references_and_preserves_passages(self):
        numbers = [355, 4220, 4175, 1535, 1421, 722, 625, 689, 3738]
        result = f.render_issues({(f.HUB, n): item("Test", n) for n in numbers})
        self.assertIn("[Findings](FINDINGS.md)", result)
        for n in numbers:
            self.assertEqual(result.count(f"[Hub #{n}]"), 1)
        self.assertIn("Def. A.6.1(i)<br>2022-12-17 · p. 408", result)
        self.assertIn("Prop. 3.4.5<br>2026-07-30 · p. 99", result)
        for page in ("lean-htt", "lean-shared", "rzk-mrsk"):
            self.assertIn(f"](finding/{page}.md#code-references)", result)
        self.assertEqual(result.count("<details>"), len(numbers))
        self.assertEqual(result.count("</details>"), len(numbers))

    def test_new_matches_stay_in_the_issue_index_without_credit(self):
        result = f.render_issues({(f.HUB, 355): item("Test", 355),
                                  ("other", 355): item("[RV] New claim | </details>", 355)})
        front = result.split("<details>", 1)[0]
        self.assertIn("[RV] New claim ｜ ＜/details＞", front)
        self.assertIn("| — | — |", front)
        self.assertNotIn("[Human · ", front)

    def test_search_hints_do_not_mix_works_or_duplicate_a_guide_entry(self):
        data = {(f.HUB, 9001): item("[Source erratum] Cisinski 7.4.7: check", 9001),
                (f.HUB, 9002): item("[RV] check | </details>", 9002),
                (f.HUB, 9003): item("Cisinski, Cnossen and Walde", 9003),
                (f.HUB, 4220): item("[RV] already included", 4220)}
        guide = f.GUIDE.read_text(encoding="utf-8")
        pages = f.render_pages(guide, data)
        front, footer = pages["cisinski"].split("<details>")
        self.assertNotIn("Hub #9001", front)
        self.assertIn("[#1908]", front)
        self.assertIn("Hub #9001", footer)
        self.assertNotIn("| Issue |", footer)
        self.assertTrue(footer.rstrip().endswith("</details>"))
        self.assertIn("check ｜ ＜/details＞", pages["riehl-verity"])
        self.assertNotIn("Hub #9003", pages["cisinski"])
        self.assertNotIn("already included", pages["riehl-verity"])
        self.assertEqual(pages, f.render_pages(guide, dict(reversed(list(data.items())))))

    def test_cross_page_duplicates_and_mislabelled_links_fail(self):
        issue = f"[#8](https://github.com/{f.ORG}/{f.HUB}/issues/8)"
        first = "## Source texts\n### First paper\n"
        row = f"| {issue} | Edition | Test | 1 | Note | — | — |"
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            list(f.guide_rows(first + row + "\n### Second paper\n" + row))
        with self.assertRaisesRegex(ValueError, "Invalid"):
            list(f.guide_rows(first + row.replace("#8", "#9")))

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
            f.render_issues({})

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
