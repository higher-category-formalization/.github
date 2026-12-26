r"""Find candidate links between refuted HTT items and published passage reports.

Run in the organization repository with an existing local Book clone.

  python3 -B scripts/htt_refutations.py ../higher-topos-theory 49aa156 7a0e711
  python3 -B scripts/htt_refutations.py ../higher-topos-theory 49aa156 7a0e711 \
      --compare bc43403c 7a0e711

Give the Book revision first and the profile revision second in each pair.
The optional pair supplies the earlier baseline. Git reads committed files
only. JSON goes to stdout. Only explicit paths in ledger notes are tracked
for Lean file changes. An absent file has a null blob ID. A changed blob
can reflect edits unrelated to the claim. Unlisted files, transitive imports
and changes to live issue comments are outside this comparison.

Review each linked passage before drawing conclusions.
A report may concern a proof step or just one clause. Its checks stay attached
to that report. No matching, change or absence of a name grants or removes credit.
"""

import argparse
from collections import defaultdict
from dataclasses import dataclass
import csv
import io
import json
import os
from pathlib import Path
import re
import subprocess

from findings import ORG, human_outcome
from source_reports import LEDGERS, plain

ROOT = Path(__file__).resolve().parents[1]
LEDGER = "docs/ledger.csv"
GUIDE = "profile/finding/htt.md"
BASE = f"https://github.com/{ORG}/"
FIELDS = ["ref", "kind", "subsection", "pdf_page", "printed_page",
          "status", "lean_declarations", "notes"]
REF = r"[1-7A](?:\.\d+){3}"
FULL = re.compile(rf"(?<![\w.]){REF}(?!\w|\.\w)")
LEAN_FILE = re.compile(r"(?<![\w/])(?:HigherToposTheory|Examples)/(?:[\w-]+/)*[\w-]+\.lean\b")
END = re.compile(rf"\s*[-–—]\s*({REF}|\.?\d+)(?!\w|\.\w)")
NEXT = re.compile(r"(?:\([a-z0-9]+\))?\s*,\s*\.(\d+)(?!\w|\.\w)")
ISSUE = re.compile(rf"\[[^]]*#(\d+)\]\(({re.escape(BASE)}[\w.-]+/issues/\1)\)(<br>\*Auto\*)?")


def passages(location, known):
    """Read only numbered passages. Expand local ranges and explicit .suffix lists."""
    title = plain(location.partition("<br>")[0])
    refs = set()
    for match in FULL.finditer(title):
        if re.search(r"\b(?:before|after)\s+(?:\w+\.?\s+)?$", title[:match.start()], re.I):
            continue
        prefix, start = match[0].rsplit(".", 1)
        pos = match.end()
        while True:
            last = start
            end = END.match(title, pos)
            if end:
                bound = end[1].lstrip(".")
                if "." in bound and bound.rsplit(".", 1)[0] != prefix:
                    raise ValueError(f"Unclear HTT range in {title}")
                last = bound.split(".")[-1]
                pos = end.end()
            if not 0 <= int(last) - int(start) < len(known):
                raise ValueError(f"Invalid HTT range in {title}")
            for i in range(int(start), int(last) + 1):
                ref = f"{prefix}.{i}"
                if ref not in known:
                    raise ValueError(f"Unknown HTT item {ref} in {title}")
                refs.add(ref)
            suffix = NEXT.match(title, pos)
            if not suffix:
                break
            start, pos = suffix[1], suffix.end()
    return refs


def read_ledger(text):
    reader = csv.reader(io.StringIO(text, newline=""), strict=True)
    if next(reader, None) != FIELDS:
        raise ValueError("Unexpected HTT ledger columns")
    rows = {}
    line = reader.line_num + 1
    for values in reader:
        if len(values) != len(FIELDS):
            raise ValueError(f"Malformed HTT entry at line {line}")
        row = dict(zip(FIELDS, values))
        ref = row["ref"]
        if (not re.fullmatch(REF, ref) or ref in rows
                or row["status"] not in {"planned", "blocked", "proved", "reused", "refuted"}):
            raise ValueError(f"Invalid or duplicate HTT entry at line {line}")
        rows[ref] = dict(row, line=line)
        line = reader.line_num + 1
    return rows


def read_guide(text, known):
    reports = {}
    for line, raw in enumerate(text.splitlines(), 1):
        if not raw.startswith("| ["):
            continue
        issue, location, summary, checks, credit = raw.strip("| ").split(" | ")
        match = ISSUE.fullmatch(issue)
        if not match or match[2] in reports:
            raise ValueError(f"Malformed or duplicate HTT issue at line {line}")
        if match[3] and (checks, credit) != ("—", "—"):
            raise ValueError("Automatic reports cannot carry checks")
        human_outcome(checks, credit)
        reports[match[2]] = dict(line=line, passage=location, report=summary,
                                 checks=checks, automatic=bool(match[3]),
                                 refs=passages(location, known))
    total = re.search(r"^Jacob Lurie · IAS edition of April 9, 2017 [^\n]*?· "
                      r"(\d+) preliminary reports?\b", text, re.M)
    if not total or int(total[1]) != len(reports):
        raise ValueError("Check HTT guide edition and report count")
    return reports


@dataclass
class Snapshot:
    book: str
    profile: str
    rows: dict
    reports: dict
    by_ref: dict


def snapshot(book, profile, ledger, guide, blobs):
    rows = read_ledger(ledger)
    reports = read_guide(guide, rows)
    for row in rows.values():
        paths = set(LEAN_FILE.findall(row["notes"]))
        row["files"] = {p: blobs.get(p) for p in sorted(paths)}
    by_ref = defaultdict(set)
    for url, report in reports.items():
        for ref in report["refs"]:
            by_ref[ref].add(url)
    return Snapshot(book, profile, rows, reports, by_ref)


def build(data):
    links = {}
    for url, report in data.reports.items():
        refs = [r for r in report["refs"] if data.rows[r]["status"] == "refuted"]
        if not refs:
            continue
        links[url] = {
            "guide": f"{BASE}.github/blob/{data.profile}/{GUIDE}?plain=1#L{report['line']}",
            "passage": report["passage"], "checks": report["checks"],
            "automatic": report["automatic"], "refuted_refs": sorted(refs),
        }

    items = {}
    for ref, row in data.rows.items():
        if row["status"] != "refuted":
            continue
        names = [s for s in row["lean_declarations"].split("|") if s.strip()]
        items[ref] = {
            "ledger": f"{BASE}higher-topos-theory/blob/{data.book}/{LEDGER}?plain=1#L{row['line']}",
            "printed_page": row["printed_page"],
            "declaration_count": len(names),
            "files": row["files"],
            "reports": sorted(data.by_ref.get(ref, ())),
        }

    missing = [r for r in items if not items[r]["reports"]]
    return {
        "book": data.book, "profile": data.profile,
        "counts": {"refuted": len(items), "matched": len(items) - len(missing),
                   "associations": sum(len(v["reports"]) for v in items.values()), "reports": len(links)},
        "unmatched": missing,
        "multiple_reports": [r for r in items if len(items[r]["reports"]) > 1],
        "shared_reports": [u for u in links if len(links[u]["refuted_refs"]) > 1],
        "items": items, "reports": links,
    }


def git(repo, *args):
    return subprocess.check_output(
        ["git", "-C", repo, *args],
        env=dict(os.environ, GIT_NO_LAZY_FETCH="1", GIT_NO_REPLACE_OBJECTS="1"),
    ).decode("utf-8")


def commit(repo, revision):
    return git(repo, "rev-parse", "--verify", "--end-of-options", revision + "^{commit}").strip()


def load(repo, book, profile):
    book, profile = commit(repo, book), commit(ROOT, profile)
    ledger = git(repo, "cat-file", "blob", f"{book}:{LEDGER}")
    guide = git(ROOT, "cat-file", "blob", f"{profile}:{GUIDE}")
    blobs = {}
    tree = git(repo, "ls-tree", "-rz", book, "Examples", "HigherToposTheory")
    for entry in tree.split("\0")[:-1]:
        meta, path = entry.split("\t", 1)
        blobs[path] = meta.split()[2]
    result = snapshot(book, profile, ledger, guide, blobs)
    if len(result.rows) != LEDGERS["htt"][2]:
        raise ValueError("Incomplete HTT ledger")
    return result


def changes(old, new):
    if old.rows.keys() != new.rows.keys():
        raise ValueError("HTT numbered population changed")
    edits = {}
    for ref, row in old.rows.items():
        current = new.rows[ref]
        if any(row[k] != current[k] for k in FIELDS[:5]):
            raise ValueError(f"Source identity changed for {ref}")
        if "refuted" not in (row["status"], current["status"]):
            continue
        fields = [k for k in (*FIELDS[5:], "files") if row[k] != current[k]]
        left, right = old.by_ref.get(ref, set()), new.by_ref.get(ref, set())
        if left != right:
            fields.append("associations")
        for key in ("passage", "report", "checks", "automatic"):
            if any(old.reports[u][key] != new.reports[u][key] for u in left & right):
                fields.append(key)
        if fields:
            edits[ref] = dict(before=row["status"], after=current["status"],
                              changed=fields, added=sorted(right - left), removed=sorted(left - right))
    return {"book": old.book, "profile": old.profile, "recheck": edits}


def main():
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("book_clone", type=Path)
    parser.add_argument("book")
    parser.add_argument("profile")
    parser.add_argument("--compare", nargs=2, metavar=("EARLIER_BOOK", "EARLIER_PROFILE"))
    args = parser.parse_args()
    current = load(args.book_clone, args.book, args.profile)
    result = build(current)
    if args.compare:
        result["baseline"] = changes(load(args.book_clone, *args.compare), current)
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
