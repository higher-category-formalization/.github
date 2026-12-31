import hashlib
import json
from types import SimpleNamespace
import unittest

import finding_candidates as c
import findings as f

PIN = "3"*40
DATA = "1.1.1.1,Proposition,1.1.1,20,2,refuted,,counterexample"
DIGEST = hashlib.sha256(json.dumps([DATA.split(",")[:5]]).encode()).hexdigest()


class CandidateTests(unittest.TestCase):
    def test_missing_then_covered(self):
        rows = c.read_rows(",".join(c.FIELDS) + "\n" + DATA, DIGEST)
        entry = SimpleNamespace(slug="cisinski", location="1.1.1.1<br>p. 2")
        (missing,) = c.missing("htt", rows, [entry], PIN)
        self.assertIn("IAS p. 2", missing)
        self.assertIn(PIN+"/docs/ledger.csv?plain=1#L2", missing)
        entry.slug = "htt"
        self.assertEqual(list(c.missing("htt", rows, [entry], PIN)), [])

    def test_ambiguous_locations_and_abbreviations(self):
        rows = {f"A.2.9.{n}" for n in range(10, 30)}
        location = "A.2.9.14–17, .19–20, .22(ii), .23, .26<br>IAS pp. 837–842, 845, 847"
        self.assertEqual(list(c.references(location, rows)),
                         [f"A.2.9.{n}" for n in (14, 15, 16, 17, 19, 20, 22, 23, 26)])
        self.assertFalse(list(c.references("Before A.2.9.14", rows)))
        self.assertFalse(list(c.references("4.1.13.1", {"4.1.13"})))
        self.assertEqual(list(c.references("F.1.i", {"F.1.i"})), ["F.1.i"])

    def test_fail_closed(self):
        for body in (DATA+"\n"+DATA, DATA.replace("20,", "23,"), DATA.replace("refuted", "other")):
            with self.assertRaises(ValueError):
                c.read_rows(",".join(c.FIELDS)+"\n"+body, DIGEST)
        with self.assertRaises(ValueError):
            c.pins(lambda p: [] if "contents" in p else {"object": {"sha": PIN}})
        with self.assertRaises(ValueError):
            list(c.declarations({"repos": []}, {c.CORE: PIN}, ""))

    def test_inventory_routes_and_escapes(self):
        name = "Bridge/Foo.lean"
        item = dict(path="external/"+c.CORE+"/"+name, decls=["false_as_stated_<b>|@x"])
        repo = dict(name=c.CORE, lean_file_count=1, lean_decl_count=1, lean_files=[item],
                    rzk_files=[], rzk_file_count=0, rzk_decl_count=0)
        args = ({"repos": [repo]}, {c.CORE: PIN})
        (route, line), = c.declarations(*args, "")
        self.assertEqual(route, "lean-rzk-bridge")
        self.assertNotIn("<b>|@x", line)
        self.assertEqual(list(c.declarations(*args, name)), [])
        self.assertEqual(c.route(c.CORE, "RzkCore/Checker.lean"), "rzk-mrsk")
        self.assertEqual(c.route(c.SHARED, "Lemma.lean"), "lean-shared")
        self.assertEqual(c.route("higher-algebra", "Lemma.lean"), "ha")
        repo["lean_decl_count"] += 1
        with self.assertRaises(ValueError):
            list(c.declarations(*args, ""))

    def test_no_candidates_become_reports(self):
        guide = f.GUIDE.read_text()
        entries, _ = f.catalog(guide, {})
        base = f.render_pages(guide, entries, {})
        changed = f.render_pages(guide, entries, {}, [("lean-rzk-bridge", "- example")])
        self.assertIn("- example", changed["lean-rzk-bridge"])
        for key, page in base.items():
            rows = lambda text: [line for line in text.splitlines() if line.startswith("| [")]
            self.assertEqual(rows(page), rows(changed[key]))
