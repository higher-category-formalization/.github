import csv
import unittest

import audit as a


class PilotTest(unittest.TestCase):
    def test_rank_without_replacement(self):
        keys = list(map(str, range(145)))
        chosen = a.draw("Findings", keys)
        self.assertEqual(chosen, a.draw("Findings", keys[::-1]))
        self.assertEqual(len(set(chosen)), 20)
        with self.assertRaises(ValueError):
            a.draw("Findings", keys[:-1] + [keys[0]])

    def test_book_prompts_follow_the_frozen_draw(self):
        with (a.ROOT / "sample.csv").open(encoding="utf-8", newline="") as f:
            sample = [r for r in csv.DictReader(f) if r["track"] == "Book"]
        prompts = (a.ROOT / "BOOK.md").read_text(encoding="utf-8").split("<details>")[1:]
        self.assertEqual(len(prompts), len(sample))
        for row, prompt in zip(sample, prompts):
            line, kind, _, page = row["locator"].split()
            self.assertIn(f"{kind} {row['id']} · IAS p. {page} ·", prompt)
            self.assertIn(f"{a.LEDGER_URL}?plain=1#L{line})", prompt)
            self.assertIn(".lean#L", prompt)

    def test_render_and_prior(self):
        sample = (a.ROOT / "sample.csv").read_text()
        prior = (a.ROOT / "prior.csv").read_text()
        empty = "track,id,outcome,evidence\n"
        page = a.render(sample, empty, prior)
        self.assertIn("145 | 20 | 0 | 20 | 4", page)
        review = empty + f"Findings,1289,inconclusive,{a.HUB}/issues/1289\n"
        page = a.render(sample, review, prior)
        self.assertIn("145 | 20 | 1 | 19 | 4", page)
        self.assertIn("Inconclusive **1**", page)

    def test_invalid_records(self):
        header = "track,id,outcome,evidence\n"
        row = f"Findings,1289,supported,{a.HUB}/issues/1289\n"
        for bad in (row + row, row.replace("supported", "matches"),
                    row.replace("1289", "99999"), row.replace("github.com", "example.org"),
                    row.replace("/1289", "/999"), row.replace("https:", "http:")):
            with self.assertRaises(ValueError):
                a.reviews(header + bad, {("Findings", "1289")})

    def test_committed_output(self):
        read = lambda name: (a.ROOT / name).read_text(encoding="utf-8")
        self.assertEqual(a.render(read("sample.csv"), read("reviews.csv"), read("prior.csv")),
                         read("README.md"))
