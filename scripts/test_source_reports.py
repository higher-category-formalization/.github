import unittest
from unittest.mock import patch

import findings as f
import source_reports as sr


def issue(title, body="", **kw):
    return dict(title=title, body=body, labels=[{"name": "source:erratum"}], **kw)


class ReportTests(unittest.TestCase):
    def setUp(self):
        # Offline fixtures, including two different books with a 3.4.5.
        tables = {"htt": {"2.0.0.1": 53, "2.1.2.11": 65, "3.0.0.1": 144, "5.0.0.1": 314,
                          "A.3.2.20": 864},
                  "riehl-verity": {"F.1.i": 553, "3.4.5": 111},
                  "cisinski": {"3.4.5": 99, "3.8.13": 129, "5.1.7": 189,
                               "7.4.7": 361, "7.4.9": 362, "7.5.21": 381}}
        self.ledger = patch.object(sr, "ledger", side_effect=tables.__getitem__)
        self.ledger.start()
        self.addCleanup(self.ledger.stop)
        self.guide = f.GUIDE.read_text(encoding="utf-8")

    def test_live_style_reference_and_summary_are_separate_from_pdf_coordinates(self):
        item = issue("[Source erratum] Cisinski 7.5.21: check pullback invariance",
                     "## Reference\n\nCisinski, Proposition 7.5.21, printed pp. 381–382 "
                     "([author PDF, physical pp. 397–398](https://example.org/a.pdf#page=398)). "
                     "The statement assumes y′ fibrant. The proof also requires y fibrant. "
                     "Independently checked.\n\n## Proof\n\nDetails.")
        slug, report = sr.extract(item)
        self.assertEqual(slug, "cisinski")
        self.assertEqual(report.location, "7.5.21<br>pp. 381–382")
        self.assertEqual(report.text, "The statement assumes y′ fibrant. The proof also requires y fibrant.")
        self.assertEqual(f.destination(report), ("Chapter 7", "Section 7.5"))

    def test_summary_prefers_the_discrepancy_to_a_verdict_or_an_isolated_example(self):
        maps = issue("Cisinski 5.1.7: the cylinder maps do not agree at the corner",
                     "## Reference\nTheorem 5.1.7, printed p. 189. The two restrictions are incompatible.\n\n"
                     "## Correction\nThe theorem remains valid.")
        self.assertEqual(sr.extract(maps)[1].text, "The two restrictions are incompatible.")
        group = issue("Cisinski 3.8.13: opposite multiplication is hg, not h⁻¹g⁻¹",
                      "## Reference\nRemark 3.8.13, printed pp. 129–130.\n\n"
                      "In particular the operation fails associativity in this example.")
        self.assertEqual(sr.extract(group)[1].text, "opposite multiplication is hg, not h⁻¹g⁻¹.")
        group["body"] += "\n\n## Summary\nReverse the factors in the definition."
        self.assertEqual(sr.extract(group)[1].text, "Reverse the factors in the definition.")

    def test_preserve_a_clause_and_prefer_the_obstruction_to_a_proof_fragment(self):
        item = issue("Cisinski 7.4.9(b): minimal markings obstruct the lifting argument",
                     "Thus k does not preserve the marking.")
        _, report = sr.extract(item)
        self.assertEqual(report.location, "7.4.9(b)<br>2026-07-30 · p. 362 (ledger)")
        self.assertEqual(report.text, "minimal markings obstruct the lifting argument.")
        self.assertEqual(f.destination(report), ("Chapter 7", "Section 7.4"))

    def test_numbered_ranges_include_full_printed_span_and_roman_exercises(self):
        cis = issue("Cisinski 7.4.7–9: relative matching objects",
                    "Reference: printed pp. 361–363 (PDF p. 377).\n"
                    "Summary: The matching map uses the wrong factor.")
        rv = issue("[RV source erratum] Exercise F.1.i: add an isofibration",
                   "**Source:** Riehl and Verity. PDF p. 567.\n## Correction\n\nRequire an isofibration.")
        self.assertEqual(sr.extract(cis)[1].location, "7.4.7–9<br>pp. 361–363")
        report = sr.extract(rv)[1]
        self.assertEqual(report.location, "F.1.i<br>2025-06-05 · p. 553 (ledger)")
        self.assertEqual(f.destination(report), ("Appendix F", "Section F.1"))

    def test_catalog_covers_all_numbered_units_and_sections(self):
        counts = {"ha": (9, 46), "htt": (8, 29), "riehl-verity": (18, 83), "cisinski": (7, 52),
                  "synthetic-category-theory": (22, 129)}
        self.assertEqual(set(f.BOOK_TITLES), set(f.BOOKS.values()))
        for slug, book in f.BOOK_TITLES.items():
            titles = book["titles"]
            chapters = {k for k in titles if "." not in k}
            sections = {k for k in titles if k.count(".") == 1}
            if slug != "ha":
                self.assertEqual(chapters | sections, set(titles))
            self.assertEqual((len(chapters), len(sections)), counts[slug])
            self.assertEqual({n.partition(".")[0] for n in sections}, chapters)
            self.assertEqual([k for k, v in titles.items() if not v], ["A"] if slug == "htt" else [])
            if slug in sr.LEDGERS:
                self.assertEqual(book["edition"], sr.LEDGERS[slug][1])

    def test_book_sections_are_nested_and_share_one_table_per_section(self):
        pages = f.render_pages(self.guide, *f.catalog(self.guide, {}))
        for slug in f.BOOKS.values():
            with self.subTest(book=slug):
                page = pages[slug]
                seen = set()
                parent = section = None
                for line in page.splitlines():
                    if line.startswith(("## ", "### ")):
                        level, label = line.split(" ", 1)
                        heading, _, title = label.partition(" — ")
                        number = heading.split()[-1]
                        expected = f.BOOK_TITLES[slug]["titles"][number]
                        self.assertEqual(title, expected or "")
                        if title:
                            self.assertEqual(page.count(f'<a id="{f.heading_id(heading)}"></a>'), 1)
                        self.assertNotIn(number, seen)
                        seen.add(number)
                        if level == "##":
                            self.assertRegex(heading, r"^(Chapter \d+|Appendix [A-F])$")
                            parent, section = number, None
                        else:
                            self.assertTrue(heading.startswith(f"Section {parent}."))
                            section = number
                    elif line.startswith("| Issue |"):
                        self.assertIsNotNone(section)
                        section = None
                self.assertTrue(seen)
                self.assertEqual(page.count("### Section "), page.count("| Issue |"))
        self.assertIn("### Section 4.1 — Cofinality", pages["htt"])
        self.assertIn("### Section A.2 — Enriched Categories and Enriched Functors", pages["riehl-verity"])
        self.assertIn("### Section 4.1 — Catégories fibrées en ∞-groupoïdes", pages["cisinski"])
        self.assertIn("### Section 13.4 — Descent and Quillen’s Theorem B", pages["synthetic-category-theory"])

    def test_introductory_items_always_have_a_category_before_the_first_section(self):
        records = {(f.HUB, 9000 + n): issue(f"HTT {n}.0.0.1: an assumption is missing")
                   for n in (2, 3, 5)}
        records[f.HUB, 355] = issue("HTT 2.1.2.11: fixed section")
        entries, pending = f.catalog(self.guide, records)
        page = f.render_pages(self.guide, entries, pending)["htt"]
        index = f.render_issues(records, entries)
        for view, level in ((page, "###"), (index, "#####")):
            for n in (2, 3, 5):
                self.assertNotIn(f"Section {n}.0", view)
                intro = f"{level} Chapter introduction (before Section {n}.1)"
                self.assertLess(view.index(f"# Chapter {n} — "), view.index(intro))
                self.assertIn(intro + "\n\n| Issue |", view)
                self.assertLess(view.index(intro), view.index(f"/issues/{9000 + n})"))
            self.assertLess(view.index("/issues/9002)"), view.index("# Section 2.1 — Left Fibrations"))

    def test_issue_index_keeps_distinct_bookmarks_for_shared_numbers(self):
        records = {(f.HUB, n): issue("Source erratum") for n in (355, 4233)}
        entries, _ = f.catalog(self.guide, records)
        index = f.render_issues(records, entries)
        self.assertIn('<a id="section-21"></a>\n\n##### Section 2.1 — Left Fibrations', index)
        self.assertIn('<a id="section-21-1"></a>\n\n##### Section 2.1 — Factorisation systems', index)

    def test_first_report_in_a_section_and_renumbered_editions(self):
        def example(date, ref="10.2.1"):
            return issue(f"CCW Theorem {ref}: a hypothesis is missing",
                         f"Source: {date}, printed p. 300.\nSummary: Add a smallness restriction.")
        records = {(f.HUB, 9100): example("2026-11-14")}
        entries, pending = f.catalog(self.guide, records)
        page = f.render_pages(self.guide, entries, pending)["synthetic-category-theory"]
        self.assertIn("## Chapter 10 — Natural numbers and simplices", page)
        self.assertIn("### Section 10.2 — The natural numbers", page)
        self.assertIn("[#9100]", page)
        self.assertNotIn("### Section 10.1", page)
        records[f.HUB, 9101] = example("2026-12-10")
        records[f.HUB, 9102] = example("2026-11-14", "22.1.1")
        entries, pending = f.catalog(self.guide, records)
        page = f.render_pages(self.guide, entries, pending)["synthetic-category-theory"]
        for view in (page, f.render_issues(records, entries)):
            self.assertIn("Section 10.2 — The natural numbers (2026-11-14) / Posets (2026-12-10)", view)
            self.assertNotIn("Chapter 22", view)
        self.assertIn("Hub #9102", pending["synthetic-category-theory"][0])
        self.assertEqual(sum(e.automatic for e in entries), 2)

    def test_automatic_reports_join_earlier_chapters_in_both_views(self):
        records = {(f.HUB, n): issue("Cisinski editorial report") for n in (4233, 4175, 4260)}
        records[f.HUB, 9001] = issue("Cisinski 3.4.5: interchange the evaluations")
        records[f.HUB, 9002] = issue("Cisinski 7.4.9: check the matching map")
        records[f.HUB, 9003] = issue("Cisinski 7.4.7: reverse the matching map")
        entries, pending = f.catalog(self.guide, records)
        page = f.render_pages(self.guide, entries, pending)["cisinski"]
        index = f.render_issues(records, entries)
        for view in [page, index]:
            self.assertEqual(view.count(" Chapter 3 — "), 1)
            self.assertEqual(view.count(" Section 3.4 — "), 1)
            self.assertEqual(view.count(" Section 7.4 — "), 1)
            positions = [view.index(label) for label in (" Section 3.4 — ", "/issues/4175)",
                         "/issues/9001)", " Chapter 5 — ", " Chapter 7 — ", " Section 7.4 — ",
                         "/issues/9003)", "/issues/9002)")]
            self.assertEqual(positions, sorted(positions))

    def test_numbered_chapters_precede_appendices_and_sections_sort_numerically(self):
        refs = ["A.10.i", "B.1.1", "10.3.8", "A.2.9", "2.10.5", "2.3.5"]
        groups = {f.destination(sr.Report("riehl-verity", ref, "", "")): ref for ref in refs}
        self.assertEqual(list(f.ordered_groups("riehl-verity", groups).values()),
                         ["2.3.5", "2.10.5", "10.3.8", "A.2.9", "A.10.i", "B.1.1"])

    def test_ledger_uses_exact_work_and_version(self):
        for source, page in (("RV", 111), ("Cisinski", 99)):
            report = sr.extract(issue(f"[{source}] 3.4.5: interchange the evaluations"))[1]
            self.assertIn(f"p. {page} (ledger)", report.location)
        other = issue("[Cisinski] 3.4.5: interchange the evaluations", "Edition: 2019-07-04")
        self.assertIsNone(sr.extract(other)[1])
        other["body"] += "\nPrinted page: 101"
        self.assertIn("2019-07-04 · p. 101", sr.extract(other)[1].location)

    def test_htt_uses_the_ias_ledger_and_respects_explicit_proof_pages(self):
        item = issue("[HTT source erratum] Lemma A.3.2.20",
                     "## Problem\n\nThe target also needs cofibrant objects.")
        report = sr.extract(item)[1]
        self.assertEqual(report.location, "A.3.2.20<br>IAS p. 864 (ledger)")
        self.assertEqual(f.destination(report), ("Appendix A", "Section A.3"))
        item["body"] = "Reference: Proof of A.3.2.20, IAS p. 865 (PDF p. 883).\n" + item["body"]
        self.assertEqual(sr.extract(item)[1].location, "A.3.2.20<br>IAS p. 865")
        item["body"] = "Reference: March 2012, printed p. 864.\n" + item["body"]
        self.assertIsNone(sr.extract(item)[1])

    def test_ccw_is_its_own_book_and_never_borrows_cisinski_pages(self):
        item = issue("CCW Theorem 13.4.5",
                     "Cisinski, Cnossen and Walde, Synthetic Category Theory.\n\n"
                     "* 10 December 2026, printed p. 415 (PDF p. 425)\n"
                     "* 14 November 2026, printed p. 407 (PDF p. 417)\n\n"
                     "Summary: Presheaf restriction preserves colimits pointwise.")
        slug, report = sr.extract(item)
        self.assertEqual(slug, "synthetic-category-theory")
        self.assertEqual(report.location, "13.4.5<br>2026-12-10 · p. 415<br>2026-11-14 · p. 407")
        self.assertEqual(f.destination(report), ("Chapter 13", "Section 13.4"))
        item["body"] = "Summary: The result needs a separate proof."
        self.assertIsNone(sr.extract(item)[1])

    def test_versioned_paper_and_implementation_reports(self):
        paper = issue("Riehl–Shulman Proposition 8.13",
                      "Source: arXiv:1705.07442v5, Proposition 8.13, pp. 40–41.\n"
                      "Summary: The converse must quantify over every starting point.")
        slug, report = sr.extract(paper)
        self.assertEqual(slug, "papers")
        self.assertEqual(report.location, "arXiv:1705.07442v5 · 8.13<br>pp. 40–41")
        for label, dest in (("Rzk", "rzk-mrsk"), ("Lean shared", "lean-shared"),
                            ("Lean HTT", "lean-htt"), ("Lean–Rzk bridge", "lean-rzk-bridge")):
            item = issue(f"[{label}] Source correction", "Code: Example.test\nSummary: The test omits the boundary.")
            report = sr.extract(item)[1]
            self.assertEqual((report.slug, report.location), (dest, "Example.test"))

    def test_ambiguity_and_incomplete_reports_do_not_change_counts(self):
        for title, body in (
                ("RV and Cisinski 3.4.5", "Summary: Two hypotheses are missing."),
                ("HTT 2.1.2.11", "Source: Cisinski, printed p. 65.\nSummary: Check the restriction."),
                ("HTT 2.1.2.11", "Source: HTT 2.1.2.12, printed p. 65.\nSummary: Check the restriction."),
                ("HTT 2.1.2.11", "Source: HTT, printed p. 83.\nSummary: Check the restriction."),
                ("HTT 2.1.2.11", "Source: HTT, printed pp. 65–64.\nSummary: Check the restriction."),
                ("HTT 2.1.2.11", "Edition: March 2012\nSummary: Check the restriction."),
                ("Cisinski 7.4.9–7", "Reference: printed pp. 361–363.\nSummary: Check the restriction."),
                ("Cisinski 7.4.7 and 7.5.21", "Summary: Two separate passages need corrections."),
                ("CCW Theorem 13.4.5", "Source: PDF p. 425.\nSummary: The adjunction needs more detail."),
                ("[RV] F.1.i", "Summary: Independently checked by a human."),
                ("[HTT] 2.1.2.11", "No details.")):
            with self.subTest(title=title, body=body):
                records = {(f.HUB, 9000): issue(title, body)}
                entries, _ = f.catalog(self.guide, records)
                self.assertFalse(any(e.automatic for e in entries))
                self.assertIn("Hub #9000", f.render_issues(records, entries))

    def test_keyword_search_alone_cannot_publish_a_report(self):
        item = issue("[HTT source erratum] 2.1.2.11: the section must stay fixed")
        item["labels"] = []
        self.assertIsNone(sr.extract(item)[1])
        item["author_association"] = "MEMBER"
        self.assertEqual(sr.extract(item)[1].slug, "htt")
        item["state_reason"] = "not_planned"
        self.assertIsNone(sr.extract(item)[1])

    def test_ledger_failure_stops_generation_instead_of_dropping_rows(self):
        self.ledger.stop()
        sr.ledger.cache_clear()
        with patch("source_reports.subprocess.check_output", side_effect=OSError("unreachable")) as get:
            item = issue("HTT 2.1.2.11: the section must stay fixed", "Source: https://example.org/book")
            with self.assertRaises(OSError):
                f.catalog(self.guide, {(f.HUB, 9000): item})
            self.assertEqual(get.call_args.args[0][-1],
                             f"https://raw.githubusercontent.com/{f.ORG}/{sr.BOOK}/ledger.csv")

    def test_editorial_priority_uses_the_repository_as_well_as_the_number(self):
        item = issue("HTT 2.1.2.11: the section must stay fixed")
        records = {(f.HUB, 355): item, ("another", 355): item}
        entries, _ = f.catalog(self.guide, records)
        other, = [e for e in entries if e.automatic]
        self.assertEqual(other.key, ("another", 355))
        self.assertEqual(other.checks, "—")
        self.assertIn("another #355", other.issue)

    def test_untrusted_text_is_inert_and_does_not_supply_evidence(self):
        item = issue("HTT 2.1.2.11", "Summary: Use [the fixed map](https://example.org/test) | "
                     "[Human · supported] and a *different* test.\nChecked by: someone")
        _, report = sr.extract(item)
        for token in ("|", "[", "*", "https:", "someone", "\n"):
            self.assertNotIn(token, report.text)
        item["body"] = "Summary: <img src=x> @someone\n"
        self.assertIsNone(sr.extract(item)[1])

    def test_one_catalog_drives_all_views_and_editorial_entries_take_precedence(self):
        key = (f.HUB, 99999)
        item = issue("[HTT] 2.1.2.11", "Summary: The section must stay fixed.")
        records = {key: item}
        original = list(f.guide_rows(self.guide))
        entries, pending = f.catalog(self.guide, records)
        self.assertEqual(len(entries), len(original) + 1)
        auto = entries[-1]
        self.assertEqual((auto.checks, auto.credit, auto.outcome), ("—", "—", None))
        self.assertEqual(auto.path, ("Chapter 2", "Section 2.1"))
        pages = f.render_pages(self.guide, entries, pending)
        self.assertEqual(sum(p.count("/issues/99999)") for p in pages.values()), 1)
        self.assertIn("[#99999]", pages["htt"].split("### Section 2.1")[1].split("### Section 2.2")[0])
        self.assertLess(pages["htt"].index("## Chapter 7"), pages["htt"].index("## Appendix A"))
        self.assertIn(f"| {sum(e.slug=='htt' for e in original)+1} |", f.overview(entries))
        self.assertEqual(f.render_issues(records, entries).count("[Hub #99999]"), 1)
        self.assertEqual((entries, pending), f.catalog(self.guide, records))
        item["body"] = "Summary: Keep the entire base fixed."
        self.assertIn("entire base", f.catalog(self.guide, records)[0][-1].report)
        item["body"] = "Summary: Replaced summary should never appear."
        row = f"| [#99999](https://github.com/{f.ORG}/{f.HUB}/issues/99999) | 2.1.2.11<br>IAS p. 65 | Editorial text. | — | — |"
        heading = "##### Section 2.1 — Left Fibrations\n"
        edited = self.guide.replace(heading, heading + row + "\n", 1)
        updated, _ = f.catalog(edited, records)
        self.assertEqual([(e.report, e.automatic) for e in updated if e.key == key], [("Editorial text.", False)])
        self.assertEqual(f.catalog(self.guide, {})[0], original)

    def test_ledger_integrity_and_distinction_from_physical_pages(self):
        data = "ref,pdf_page,printed_page\n2.1.2.11,83,65\n"
        self.assertEqual(sr.printed_pages(data, 1), {"2.1.2.11": 65})
        for bad in (data.replace("65", "0"), data + "2.1.2.11,83,66\n", data.splitlines()[0]):
            with self.assertRaises(ValueError):
                sr.printed_pages(bad, 1)
