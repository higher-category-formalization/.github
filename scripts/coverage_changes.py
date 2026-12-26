"""Reproduce the 24–26 December HTT comparison from two local Book ledgers."""

import argparse
import csv
import hashlib
import io
from collections import Counter
from pathlib import Path

REPORT = Path(__file__).resolve().parents[1] / "profile" / "reliability"
PILOT = "7a04df3121a14e0595b0bdf11569129836324d52e8007e7868f7f8f61846d3c2"
FOLLOWUP = "8401b2e11b4d58c39491337eb58760639b0f6e9359dee5f1ada8c4f08b5eb362"
SOURCE = ["ref", "kind", "subsection", "pdf_page", "printed_page"]
FIELDS = SOURCE + ["status", "lean_declarations", "notes"]
STATUSES = ("proved", "reused", "refuted", "planned", "blocked")
COVERED = {"proved", "reused"}


def ledger(data, digest):
    if hashlib.sha256(data).hexdigest() != digest:
        raise ValueError("Wrong input. Use the raw bytes of the specified revision.")
    reader = csv.DictReader(io.StringIO(data.decode("utf-8"), newline=""), strict=True)
    if reader.fieldnames != FIELDS:
        raise ValueError("Unexpected ledger header")
    entries = {}
    for row in reader:
        ref = row["ref"]
        if not ref or ref in entries or None in row or None in row.values():
            raise ValueError(f"Missing, repeated or malformed entry {ref!r}")
        if row["status"] not in STATUSES:
            raise ValueError(f"Unexpected status for {ref}")
        entries[ref] = row
    if not entries:
        raise ValueError("Empty ledger")
    return entries


def differences(before, after):
    if before.keys() != after.keys():
        raise ValueError("The numbered population changed")
    changes = []
    for ref, old in before.items():
        new = after[ref]
        if any(old[k] != new[k] for k in SOURCE):
            raise ValueError(f"Source identity changed for {ref}")
        if old != new:
            changes.append((
                ref, old["kind"], old["printed_page"], old["status"], new["status"],
                "yes" if old["lean_declarations"] != new["lean_declarations"] else "no",
                "yes" if old["notes"] != new["notes"] else "no",
            ))
    return changes


def csv_text(changes):
    stream = io.StringIO()
    writer = csv.writer(stream, lineterminator="\n")
    writer.writerow(["ref", "kind", "printed_page", "before", "after",
                     "declarations_changed", "notes_changed"])
    writer.writerows(changes)
    return stream.getvalue()


def summary(before, after, changes):
    old, new = (Counter(r["status"] for r in rows.values()) for rows in (before, after))
    total = len(before)
    a, b = (sum(counts[s] for s in COVERED) for counts in (old, new))
    lines = [
        "| Book ledger | 24 Dec | 26 Dec | Net change |",
        "| --- | ---: | ---: | ---: |",
        f"| **Covered** | **{a:,} ({a/total:.1%})** | **{b:,} ({b/total:.1%})** | **{b-a:+,}** |",
    ]
    for s in STATUSES:
        if old[s] or new[s]:
            delta = new[s] - old[s]
            lines.append(f"| {s.title()} | {old[s]:,} | {new[s]:,} | {delta:+,} |")
    lines.append(f"| Total | {total:,} | {total:,} | 0 |")
    gained = Counter(kind for _, kind, _, x, y, *_ in changes if x not in COVERED and y in COVERED)
    same = [row for row in changes if row[3] == row[4]]
    lines += [
        "",
        f"Of {sum(gained.values())} newly covered entries, {gained['Theorem']} carry the "
        f"book label **Theorem** and {gained['Definition']} carry **Definition**.",
        "",
        f"Of {len(changes)} edited entries, {len(changes)-len(same)} changed status. "
        f"The other {len(same)} kept their status. "
        f"Of those, {sum(row[5] == 'yes' for row in same)} changed the declaration field "
        f"and {sum(row[5] == 'no' for row in same)} changed only the notes.",
    ]
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pilot", type=Path)
    parser.add_argument("followup", type=Path)
    parser.add_argument("--check", action="store_true", help="Compare without writing")
    args = parser.parse_args()
    before = ledger(args.pilot.read_bytes(), PILOT)
    after = ledger(args.followup.read_bytes(), FOLLOWUP)
    changes = differences(before, after)
    doc = REPORT / "CHANGES.md"
    start, end = "<!-- counts:start -->", "<!-- counts:end -->"
    prefix, rest = doc.read_text(encoding="utf-8").split(start)
    _, suffix = rest.split(end)
    table = summary(before, after, changes)
    outputs = {
        REPORT / "changes.csv": csv_text(changes),
        doc: f"{prefix}{start}\n\n{table}\n\n{end}{suffix}",
    }
    for path, contents in outputs.items():
        if args.check:
            if not path.exists() or path.read_bytes() != contents.encode("utf-8"):
                raise SystemExit(f"Out of date: {path.name}")
        else:
            path.write_bytes(contents.encode("utf-8"))
    print(table)


if __name__ == "__main__":
    main()
