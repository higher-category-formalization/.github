"""Reproduce the frozen HTT samples and render the public review register."""

import argparse
from collections import Counter
import csv
import hashlib
import io
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1] / "profile" / "audit"
ORG = "https://github.com/higher-category-formalization/"
HUB = ORG + "synthetic-and-analytic-higher-categories"
BOOK = "bc5b14c375e2f96467bddb248483541777a63b6f"
GUIDE = "3233defaa609ed4979554af04c6c60cc66719cc6"
LEDGER_URL = f"{ORG}higher-topos-theory/blob/{BOOK}/docs/ledger.csv"
GUIDE_URL = f"{ORG}.github/blob/{GUIDE}/profile/finding/README.md"
SEED = f"HCF-HTT-pilot-1|{BOOK}|{GUIDE}"
SIZE = 20
TRACKS = {"Book": 1212, "Findings": 145}
OUTCOMES = {
    "Book": ["matches", "partial", "mismatch", "inconclusive"],
    "Findings": ["supported", "partial", "disputed", "inconclusive"],
}
EVIDENCE = re.compile(re.escape(ORG) + r"(?:synthetic-and-analytic-higher-categories|"
                      r"higher-topos-theory|\.github)/(?:issues|pull)/[1-9]\d*"
                      r"(?:#(?:issuecomment-|discussion_r|pullrequestreview-)\d+)?")


def read_frozen(path, digest):
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != digest:
        raise ValueError(f"{path} differs from the frozen revision")
    return data.decode("utf-8")


def draw(track, population):
    if len(population) != TRACKS[track] or len(set(population)) != len(population):
        raise ValueError(f"wrong size or duplicated IDs in {track}")
    def rank(key):
        return hashlib.sha256(f"{SEED}|{track}|{key}".encode()).digest()
    return sorted(population, key=rank)[:SIZE]


def select(book, guide):
    ledger = read_frozen(book, "7a04df3121a14e0595b0bdf11569129836324d52e8007e7868f7f8f61846d3c2")
    index = read_frozen(guide, "4fc4fa83288919165b0585621027fedc4963bcbd2d0e9c21b2e7352961528e3a")
    rows = list(csv.DictReader(io.StringIO(ledger)))
    entries = [r["ref"] for r in rows if r["status"] in {"proved", "reused"}]
    by_id = {r["ref"]: (i, r) for i, r in enumerate(rows, 2)}
    lines = index.splitlines()
    start = lines.index("### Jacob Lurie — Higher Topos Theory") + 1
    reports = []
    for i, line in enumerate(lines[start:], start + 1):
        if line.startswith("### "):
            break
        match = re.match(r"^\| \[#[0-9]+\]\(" + re.escape(HUB) + r"/issues/(\d+)\)", line)
        if match:
            reports.append((match[1], i))
    result = io.StringIO()
    writer = csv.writer(result, lineterminator="\n")
    writer.writerow(["track", "id", "locator"])
    for key in draw("Book", entries):
        line, row = by_id[key]
        if not ledger.splitlines()[line-1].startswith(key + ","):
            raise ValueError("multiline ledger entry requires a line map")
        writer.writerow(["Book", key, f"{line} {row['kind']} p. {row['printed_page']}"])
    for key in draw("Findings", [k for k, _ in reports]):
        writer.writerow(["Findings", key, dict(reports)[key]])
    return result.getvalue()


def reviews(data, sample):
    reader = csv.reader(io.StringIO(data))
    if next(reader, []) != ["track", "id", "outcome", "evidence"]:
        raise ValueError("expected track,id,outcome,evidence")
    results = {}
    for track, key, outcome, url in reader:
        record = track, key
        if record not in sample or record in results:
            raise ValueError(f"unexpected or repeated review {record}")
        if outcome not in OUTCOMES[track] or not EVIDENCE.fullmatch(url):
            raise ValueError(f"invalid outcome or evidence URL for {record}")
        results[record] = outcome, url
    return results
