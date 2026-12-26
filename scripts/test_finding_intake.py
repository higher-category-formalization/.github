import unittest

import findings as f
import source_reports as sr


def case(title, target="", code="Example.test", role="MEMBER"):
    body = f"Declaration: {code}\nFinding: The comparison needs a chosen lift."
    if target:
        body += "\nImplementation: " + target
    return dict(title=title, body=body, labels=[], author_association=role)


class Intake(unittest.TestCase):
    def test_code_routes(self):
        for name, slug in (("Rzk", "rzk-mrsk"), ("mRzk", "rzk-mrsk"), ("Lean HTT", "lean-htt"),
                           ("Lean shared", "lean-shared"), ("Lean–Rzk bridge", "lean-rzk-bridge"),
                           ("Rzk / Lean bridge", "lean-rzk-bridge")):
            item = case("[Finding] HTT application", name)
            entries, pending = f.catalog(f.GUIDE.read_text(), {(f.HUB, 99127): item})
            new, = (e for e in entries if e.automatic)
            self.assertEqual((new.slug, new.checks, new.credit), (slug, "—", "—"))
            self.assertFalse(pending)

    def test_by_repository(self):
        for repo, slug in sr.REPOSITORY.items():
            item = case("[Finding] Reindexing")
            self.assertEqual(sr.extract(item, repo)[1].slug, slug)
        self.assertIsNone(sr.extract(case("[Finding] rzk-lean-core"), "rzk-lean-core")[1])
        self.assertIsNone(sr.extract(case("[Finding] Rzk and Lean shared"))[1])

    def test_trust_and_safety(self):
        item = case("[Finding] mRsk", role="NONE")
        self.assertIsNone(sr.extract(item)[1])
        item["labels"] = [{"name": "finding"}]
        self.assertEqual(sr.extract(item)[1].slug, "rzk-mrsk")
        item["labels"].append({"name": "invalid"})
        self.assertIsNone(sr.extract(item)[1])
        for item in (case("[Finding] Rzk", code="bad|[link]"), case("Rzk finding"),
                     case("[Finding] Rzk", code=""), case("[Finding] Rzk", target="??")):
            self.assertIsNone(sr.extract(item)[1])
        self.assertIsNone(f.topic(f.HUB, case("Revisit the findings index")))

    def test_higher_algebra_needs_its_own_page_evidence(self):
        item = dict(title="[Finding] Higher Algebra 2.3.1.7", labels=[], author_association="OWNER",
                    body="Summary: A second assumption is missing.")
        self.assertIsNone(sr.extract(item)[1])
        item["body"] += "\nPrinted page: 224"
        report = sr.extract(item)[1]
        self.assertEqual(report.location, "HA · 2.3.1.7<br>p. 224")
        self.assertEqual(f.destination(report), ("Jacob Lurie — Higher Algebra",))
        item["title"] += " and HTT"
        self.assertIsNone(sr.extract(item)[1])
