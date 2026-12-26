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
        if track == "Findings" and url.split("#")[0] != f"{HUB}/issues/{key}":
            raise ValueError(f"wrong Findings issue for {record}")
        results[record] = outcome, url
    return results


def render(sample_text, review_text, prior_text):
    rows = list(csv.DictReader(io.StringIO(sample_text)))
    sample = {(r["track"], r["id"]) for r in rows}
    if len(rows) != len(sample) or Counter(t for t, _ in sample) != {t: SIZE for t in TRACKS}:
        raise ValueError("incomplete or repeated sample")
    results = reviews(review_text, sample)
    prior = reviews(prior_text, sample)
    lines = [
        "# HTT audit dashboard", "",
        "[Choose an HTT passage](../REVIEW.md#choose-a-passage) · [Method](METHOD.md) · [Sample](sample.csv) · [New reviews](reviews.csv) · "
        "[Prior evidence](prior.csv) · [HTT guide](../finding/htt.md)", "",
        "The **Book** sample asks whether the Lean declarations capture the cited passage. "
        "The **Findings** sample asks whether the source supports a reported discrepancy. "
        "Each row needs a fresh human reading for this pilot. Earlier checks are shown separately. "
        "The eligible counts refer to the [fixed editions used for sampling](METHOD.md#reproduce-the-draw). "
        "Later additions to the ledger and reading guide do not change the sample.", "",
        "| Sample | Eligible | Selected | New readings | Pending | Prior records |",
        "| --- | ---: | ---: | ---: | ---: | ---: |",
    ]
    for track, total in TRACKS.items():
        count = sum(t == track for t, _ in results)
        previous = sum(t == track for t, _ in prior)
        lines.append(f"| [{track}](#{track.lower()}) | {total:,} | {SIZE} | {count} | "
                     f"{SIZE-count} | {previous} |")
    lines += ["", "A reading can be inconclusive. Pending means no new decision is recorded. "
              "These counts measure review progress. Neither sample estimates the accuracy of all AI output.",
              "", "### A discrepancy in our own summary", "",
              "For [#1805](" + HUB + "/issues/1805#issuecomment-7892029952), the issue body gives "
              "the intended simplex and cylinder terms. The frozen guide reverses the substitutions. "
              "See the [correction](" + ORG + ".github/commit/f5faba9687cf60ef162fe7ec4f8ae86f9160ebc0" +
              "). Check the original report and the summary separately.", "",
              "### Related checks", "",
              "[The archived Book pilot](" + ORG + "higher-topos-theory/pull/1900) examines three definitions "
              "in the cofinality criterion and exercises seven text mutations. Its [CI run](" + ORG +
              "higher-topos-theory/actions/runs/51525003914) tests change detection. "
              "No blinded reviewer score is available."]
    for track in TRACKS:
        counts = Counter(v[0] for k, v in results.items() if k[0] == track)
        lines += ["", f"## {track}", "",
                  " · ".join(f"{key.capitalize()} **{counts[key]}**" for key in OUTCOMES[track]), ""]
        if track == "Book":
            lines.extend(["[Read a passage first, then open its Lean declarations](BOOK.md) · "
                          f"[Fixed ledger]({LEDGER_URL}) · Rows marked proved or reused, including definitions.",
                          "", "| HTT | IAS edition, April 2017 | New reading | Prior evidence |"])
        else:
            lines.extend([f"[Fixed reading guide]({GUIDE_URL}) · Review the reported discrepancy in the cited edition. "
                          "Issue discussions can change after selection.", "",
                          "| Hub report | Frozen summary | New reading | Prior evidence |"])
        lines.append("| --- | --- | --- | --- |")
        for row in rows:
            if row["track"] != track:
                continue
            key, locator = row["id"], row["locator"]
            if track == "Book":
                number, label = locator.split(" ", 1)
                # GitHub shows CSV as a table. Use the raw source view for line anchors.
                entry = f"[{key}]({LEDGER_URL}?plain=1#L{number}) | {label}"
            else:
                entry = f"[#{key}]({HUB}/issues/{key}) | [Guide]({GUIDE_URL}?plain=1#L{locator})"
            cells = []
            for register, empty in [(results, "Pending"), (prior, "—")]:
                if (track, key) in register:
                    outcome, url = register[track, key]
                    cells.append(f"[{outcome}]({url})")
                else:
                    cells.append(empty)
            lines.append(f"| {entry} | {cells[0]} | {cells[1]} |")
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify-sample", nargs=2, type=Path, metavar=("LEDGER", "GUIDE"))
    parser.add_argument("--write", action="store_true", help="update the dashboard only")
    args = parser.parse_args()
    sample = (ROOT / "sample.csv").read_text(encoding="utf-8")
    if args.verify_sample and sample != select(*args.verify_sample):
        raise SystemExit("Sample differs from the fixed draw")
    output = render(sample, (ROOT / "reviews.csv").read_text(encoding="utf-8"),
                    (ROOT / "prior.csv").read_text(encoding="utf-8"))
    page = ROOT / "README.md"
    if args.write:
        page.write_text(output, encoding="utf-8")
    elif page.read_text(encoding="utf-8") != output:
        raise SystemExit("Stale audit dashboard. Run python3 scripts/audit.py --write")


if __name__ == "__main__":
    main()
