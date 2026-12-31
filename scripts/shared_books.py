"""Publish Riehl–Verity and Cisinski changes independently of the HTT pilot."""
from collections import Counter
import csv
import hashlib
import io
import json
from pathlib import Path
import re

from findings import human_outcome
import report_sources as source
from source_reports import LEDGERS, LEDGER_STATUSES

ROOT = Path(__file__).resolve().parents[1]
REPO = "lean-formalizations"
BASE = f"{source.BASE}/{REPO}"
# Ordered source coordinates at a964e3a. A new edition requires an explicit comparison.
BOOKS = {
    "rv": ("Riehl–Verity", "riehl-verity", "8ac785955ea7b283eee2776a339441535af8ad95e602703a584c45a5945db02a"),
    "cisinski": ("Cisinski", "cisinski", "08f8e02841743168932384508a209cbc93ad604ce74000cc616013a3cd45c45d"),
}
FIELDS = ["ref", "kind", "subsection", "pdf_page", "printed_page", "status", "lean_declarations", "notes"]
COVERED = ("proved", "reused")


def ledger(text, total, digest):
    reader = csv.DictReader(io.StringIO(text), strict=True)
    if reader.fieldnames != FIELDS:
        raise ValueError("Unexpected shared ledger schema")
    rows = {}
    for row in reader:
        ref = row["ref"]
        if (None in row or None in row.values() or ref in rows or not ref
                or row["status"] not in LEDGER_STATUSES):
            raise ValueError("Invalid or repeated ledger entry")
        if row["status"] in COVERED and not (row["lean_declarations"].strip() and row["notes"].strip()):
            raise ValueError(f"Missing evidence at {ref}")
        rows[ref] = row
    coords = [[row[k] for k in FIELDS[:5]] for row in rows.values()]
    if len(rows) != total or hashlib.sha256(json.dumps(coords).encode()).hexdigest() != digest:
        raise ValueError("Edition, source coordinates or population changed")
    return rows


def references(location, rows):
    # Only the passage cell. Do not count equation numbers such as 4.1.13.1 as 4.1.13.
    found = set()
    for m in re.finditer(r"(?<![\w.])((?:[A-F]|\d+)\.\d+\.)(\d+|[ivxlcdm]+)"
                         r"(?:[–-](\d+))?(?!\w|\.\w)", location.split("<br>")[0]):
        prefix, first, last = m.groups()
        if last and first.isdigit() and 0 <= int(last) - int(first) < 100:
            found.update(prefix + str(n) for n in range(int(first), int(last) + 1))
        else:
            found.add(prefix + first)
    return found & rows.keys()


def reports(text, rows):
    by_issue = {}
    for line in text.splitlines():
        if not line.startswith("| ["):
            continue
        issue, location, _, checks, credit = line.strip("| ").split(" | ")
        match = re.fullmatch(r"\[(?:[\w.-]+ )?#(\d+)\]\((" + re.escape(source.BASE) +
                             r"/[\w.-]+/issues/\1)\)(<br>\*Auto\*)?", issue)
        if not match or match[2] in by_issue or (match[3] and (checks, credit) != ("—", "—")):
            raise ValueError("Invalid issue, duplicate or automatic credit")
        outcome = human_outcome(checks, credit)
        by_issue[match[2]] = (references(location, rows), outcome)
    total = re.findall(r"^.+ · (\d+) preliminary reports?\b", text, re.M)
    if total != [str(len(by_issue))]:
        raise ValueError("Incomplete Findings guide")
    return by_issue


def counts(rows):
    c = Counter(row["status"] for row in rows.values())
    c["covered"] = c["proved"] + c["reused"]
    c["resolved"] = c["covered"] + c["refuted"] + c["excluded"]
    return c


def chapter_table(old, rows):
    yield "| Chapter | Resolved | Lean proof coverage | Proof coverage change |"
    yield "| --- | ---: | ---: | ---: |"
    for chapter in dict.fromkeys(ref.split(".")[0] for ref in rows):
        subset = [r for r in rows if r.startswith(chapter + ".")]
        c = counts({r: rows[r] for r in subset})
        previous = sum(old[r]["status"] in COVERED for r in subset)
        yield (f"| {chapter} | {c['resolved']}/{len(subset)} | {c['covered']}/{len(subset)} "
               f"| {c['covered']-previous:+} |")


def render(pins, progress, raw=source.raw):
    current, prior = pins
    hub = f"{source.BASE}/{source.HUB}/blob/main/okf/generated"
    lines = ["# Riehl–Verity and Cisinski in Lean", "",
             f"[Hub progress]({hub}/progress.md#riehlverity-and-cisinski-in-lean) · "
             f"[Latest checks and change lists]({source.PROFILE}/actions/workflows/shared-books.yml)", "",
             f"Comparing the [previous Shared revision]({BASE}/tree/{prior}) (\x60{prior[:7]}\x60) "
             f"with [the Hub selection]({BASE}/tree/{current}) (\x60{current[:7]}\x60). "
             "Each numbered entry counts once per book. Lean proof coverage counts proofs and reuse. "
             "Resolution also includes refuted entries and entries whose remaining work is out of scope. "
             "A note or declaration can change without affecting that count.", "",
             "| Book | Edition | Previous | Current | Change | Edited entries |",
             "| --- | --- | ---: | ---: | ---: | ---: |"]
    sections, changes = [], []
    for slug, (title, guide, digest) in BOOKS.items():
        _, edition, total = LEDGERS[guide]
        path = f"docs/ledgers/{slug}.csv"
        old, new = [ledger(raw(REPO, pin, path).decode("utf-8-sig"), total, digest) for pin in (prior, current)]
        before, now = counts(old)["covered"], counts(new)
        covered = now["covered"]
        link = f"{BASE}/blob/{current}/{path}"
        expected = (f"[{title}]({link}) — {now['proved']:,} proved · {now['reused']:,} reused / "
                    f"{total:,} ({covered/total:.2%})")
        if progress.splitlines().count(expected) != 1:
            raise ValueError(f"{title} and Hub totals or revisions disagree")
        modified = [k for k in new if old[k] != new[k]]
        for ref in modified:
            changes.append([slug, ref, old[ref]["status"], new[ref]["status"],
                            old[ref]["lean_declarations"] != new[ref]["lean_declarations"],
                            old[ref]["notes"] != new[ref]["notes"]])
        lines.append(f"| [{title}]({link}) | {edition} | {before:,} | {covered:,}/{total:,} ({covered/total:.2%}) "
                     f"| {covered-before:+} | {len(modified)} |")
        page = f"profile/finding/{guide}.md"
        checks = reports((ROOT / page).read_text(encoding="utf-8"), new)
        outcomes = Counter(outcome for _, outcome in checks.values())
        sections += ["", f"## {title}", "", f"[History]({hub}/{slug}.svg) · "
                     f"[Ledger]({link}) · [Findings]({source.PROFILE}/blob/main/{page})", "",
                     *chapter_table(old, new), "",
                     f"Of {len(checks)} reports, {len(checks)-outcomes[None]} have a human reading. "
                     "The table lists reports without recorded support, with a changed ledger entry or without a numbered match. "
                     "Numbers are navigation aids. Check the cited edition and exact claim before drawing a conclusion.", "",
                     "| Report | Numbered entries and current status | Human reading | Edited entries |",
                     "| --- | --- | --- | --- |"]
        positions = {r: i for i, r in enumerate(new, 2)}
        matched = set()
        for url, (refs, outcome) in checks.items():
            matched.update(refs)
            edited = [ref for ref in modified if ref in refs]
            if refs and not edited and outcome == "supported":
                continue
            located = ", ".join(f"[{r}]({link}?plain=1#L{positions[r]}) {new[r]['status']}"
                                for r in sorted(refs, key=positions.get))
            sections.append(f"| [#{url.split('/')[-1]}]({url}) | {located or 'Check passage'} "
                            f"| {outcome or 'Unrecorded'} | {', '.join(edited) or '—'} |")
        for status in ("blocked", "refuted"):
            pending = [r for r in new if new[r]["status"] == status and r not in matched]
            if pending:
                sections.extend(["", f"**{status.title()} without a numbered report** · " + ", ".join(pending)])
    return "\n".join(lines + sections) + "\n", changes


def main():
    hub = source.head()
    text, changes = render(source.mounts(hub, REPO),
                           source.raw(source.HUB, hub, "okf/generated/progress.md").decode())
    Path("report.md").write_text(text, encoding="utf-8")
    with Path("changes.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.writer(stream)
        writer.writerow(["book", "ref", "previous", "current", "declarations_changed", "notes_changed"])
        writer.writerows(changes)


if __name__ == "__main__":
    main()
