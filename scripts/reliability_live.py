"""Compare the mounted Book and current HTT guide with the public pilot."""
import csv
from collections import Counter
from datetime import datetime, timezone
import io
from pathlib import Path
import re
import subprocess
import tempfile

import audit
from definition_map import TARGETS
from findings import human_outcome
from source_reports import LEDGERS

ROOT = Path(__file__).resolve().parents[1]
HUB = "higher-category-formalization/synthetic-and-analytic-higher-categories"
PROFILE = audit.ORG + ".github"
BOOK = audit.ORG + "higher-topos-theory"
# The report used a later guide than the one used to draw the random sample.
REPORT_GUIDE = "26867bb9fe7a85a88c182656df4b2eed7171014d"
IDENTITY = ["ref", "kind", "subsection", "pdf_page", "printed_page"]
STATES = ("proved", "reused", "planned", "blocked", "refuted")


def git(path, *args):
    return subprocess.check_output(["git", "-C", path, *args], encoding="utf-8")


def pin(text):
    section = text.split("## Higher Topos Theory in Lean\n")
    if len(section) != 2:
        raise ValueError("Expected one HTT section")
    section = section[1].split("\n## ", 1)[0]
    pins = re.findall(re.escape(BOOK) + r"/blob/([a-f0-9]{40})/docs/ledger\.csv\)", section)
    total = re.search(r"\*\*[\d.]+%\*\* \(([\d,]+) / ([\d,]+)\)", section)
    counts = re.search(r"^([\d,]+) proved · ([\d,]+) reused · ([\d,]+) refuted · ", section, re.M)
    if len(pins) != 1 or not total or not counts:
        raise ValueError("Changed Hub report format")
    return pins[0], tuple(int(v.replace(",", "")) for v in total.groups() + counts.groups())


def ledger(text):
    reader = csv.DictReader(io.StringIO(text), strict=True)
    if reader.fieldnames != IDENTITY + ["status", "lean_declarations", "notes"]:
        raise ValueError("Unexpected ledger header")
    result = {}
    for r in reader:
        ref = r["ref"]
        if (None in r or None in r.values() or ref in result or r["status"] not in STATES
                or not re.fullmatch(r"[1-7A](?:\.\d+){3}", ref)):
            raise ValueError("Invalid ledger row")
        result[ref] = r
    return result


def compare(old, new, expected):
    now = Counter(r["status"] for r in new.values())
    if (now["proved"] + now["reused"], len(new), now["proved"], now["reused"], now["refuted"]) != expected:
        raise ValueError("Hub and Book totals differ")
    if old.keys() != new.keys():
        raise ValueError("HTT population changed")
    changes = []
    for ref, row in old.items():
        other = new[ref]
        if any(row[k] != other[k] for k in IDENTITY):
            raise ValueError(f"Edition changed at {ref}")
        if row != other:
            # Same export as the dated 24–26 December comparison (#30).
            changes.append((ref, row["kind"], row["printed_page"], row["status"], other["status"],
                            "yes" if row["lean_declarations"] != other["lean_declarations"] else "no",
                            "yes" if row["notes"] != other["notes"] else "no"))
    return changes


def evidence(text, frozen=False):
    if frozen:
        text = text.split("### Jacob Lurie — Higher Topos Theory\n", 1)[1].split("\n### ", 1)[0]
    seen = set()
    counts = Counter()
    for line in text.splitlines():
        if not line.startswith("| ["):
            continue
        issue, _, _, checks, credit = line.strip("| ").split(" | ")
        url = re.search(r"\]\((https://github\.com/higher-category-formalization/[\w.-]+/issues/\d+)\)", issue)
        if not url or url[1] in seen:
            raise ValueError("Invalid or repeated report")
        seen.add(url[1])
        if "*Auto*" in issue and (checks != "—" or credit != "—"):
            raise ValueError("Unexpected automatic verification credit")
        human = human_outcome(checks, credit)
        counts["Machine"] += int("[Machine]" in checks)
        counts["Independent"] += int("[Independent]" in checks)
        counts["Human"] += int(bool(human))
        counts["Any check"] += int(checks != "—")
        if human:
            counts[human] += 1
    counts["Reports"] = len(seen)
    if frozen:
        expected = 146
    else:
        matches = re.findall(r"^Jacob Lurie · IAS edition of April 9, 2017 .*?· (\d+) preliminary reports?", text, re.M)
        if len(matches) != 1:
            raise ValueError("Invalid HTT guide header")
        expected = int(matches[0])
    if not seen or len(seen) != expected:
        raise ValueError("Incomplete guide")
    return counts


def excerpt(source, name):
    """Read the named top-level block in the style of the 12 selected declarations."""
    lines = source.splitlines()
    pattern = rf"^(?:@\[expose\] )?(?:def|abbrev|theorem) {re.escape(name)}\s"
    found = [i for i, line in enumerate(lines) if re.match(pattern, line + " ")]
    if len(found) != 1:
        return None
    start, = found
    end = start + 1
    while end < len(lines) and (not lines[end] or lines[end][0].isspace()):
        end += 1
    block = "\n".join(lines[start:end]).rstrip()
    return start + 1, start + len(block.splitlines()), block


def tracked(repo, book, old, new):
    lines = ["| HTT | Selected declaration | Pilot → current | Text | Source file |",
             "| --- | --- | --- | --- | --- |"]
    for ref, module, name, _ in TARGETS:
        path = "HigherToposTheory/" + module + ".lean"
        files = [git(repo, "ls-tree", rev, "--", path).strip() for rev in (audit.BOOK, book)]
        state = "Unchanged" if files[0] == files[1] else "Changed"
        a, b = [excerpt(git(repo, "show", rev + ":" + path), name) if obj else None
                for rev, obj in zip((audit.BOOK, book), files)]
        displayed = "\x60" + name + "\x60"
        text = "Check location"
        if a and b:
            text = "Unchanged" if a[2] == b[2] else "Read again"
            displayed = (f"[{displayed}]({BOOK}/blob/{book}/{path}#L{b[0]}-L{b[1]})"
                         f" · [pilot]({BOOK}/blob/{audit.BOOK}/{path}#L{a[0]}-L{a[1]})")
        if name not in [n.strip().split(".")[-1] for n in new[ref]["lean_declarations"].split("|")]:
            state = "Check ledger link"
        lines.append(f"| {ref} | {displayed} | {old[ref]['status']} → {new[ref]['status']} | {text} | {state} |")
    return lines


def report(hub, profile, repo, book, expected, out):
    old, new = [ledger(git(repo, "show", rev + ":docs/ledger.csv")) for rev in (audit.BOOK, book)]
    if len(old) != LEDGERS["htt"][2]:
        raise ValueError("Incomplete Book")
    changes = compare(old, new, expected)
    earlier, latest = [Counter(r["status"] for r in data.values()) for data in (old, new)]
    before, after = [c["proved"] + c["reused"] for c in (earlier, latest)]
    historical = evidence(git(ROOT, "show", REPORT_GUIDE + ":profile/finding/README.md"), True)
    live = evidence(git(ROOT, "show", profile + ":profile/finding/htt.md"))
    pilot = [git(ROOT, "show", profile + ":profile/audit/" + path) for path in ("sample.csv", "reviews.csv", "prior.csv")]
    audit.render(*pilot)
    fresh = Counter(r["track"] for r in csv.DictReader(io.StringIO(pilot[1])))
    lines = ["# HTT reliability updates", "",
             f"Checked {datetime.now(timezone.utc):%d %b %Y, %H:%M UTC} · "
             f"[Hub {hub[:7]}]({audit.HUB}/blob/{hub}/okf/generated/progress.md) · "
             f"[Book {book[:7]}]({BOOK}/blob/{book}/docs/ledger.csv) · "
             f"[Guide {profile[:7]}]({PROFILE}/blob/{profile}/profile/finding/htt.md)", "",
             f"[24 December report]({PROFILE}/blob/{profile}/profile/reliability/README.md) · "
             f"[Latest runs and full change lists]({PROFILE}/actions/workflows/reliability-live.yml)", "",
             "## Book", "",
             "| Entries | Pilot | Current | Change |", "| --- | ---: | ---: | ---: |",
             f"| **Covered** | {before:,} ({before/len(old):.1%}) | {after:,} ({after/len(new):.1%}) | {after-before:+,} |"]
    for s in STATES:
        lines.append(f"| {s.title()} | {earlier[s]:,} | {latest[s]:,} | {latest[s]-earlier[s]:+,} |")
    same = sum(a == b for _, _, _, a, b, *_ in changes)
    lines += ["", f"All {len(old):,} references remain in the denominator. Coverage counts proved and reused entries. "
              f"Of {len(changes):,} edited rows, {same:,} kept the same status. Notes or declaration lists can still change.", "",
              "## Findings", "",
              f"[Pilot guide]({PROFILE}/blob/{REPORT_GUIDE}/profile/finding/README.md) and current guide. "
              "Checks may overlap and cover only part of a report. Selected reviews cannot estimate accuracy.", "",
              "| Reports | Pilot | Current | Change |", "| --- | ---: | ---: | ---: |"]
    for key in ["Reports", "Any check", "Machine", "Independent", "Human", *audit.OUTCOMES["Findings"]]:
        lines.append(f"| {key.capitalize()} | {historical[key]} | {live[key]} | {live[key]-historical[key]:+} |")
    lines += ["", f"[Fresh readings of the fixed samples]({PROFILE}/blob/{profile}/profile/audit/README.md) · "
              f"Book {fresh['Book']}/{audit.SIZE} · Findings {fresh['Findings']}/{audit.SIZE}. Earlier evidence is separate.", "",
              "## Selected definitions", "",
              "Text compares the declaration and its indented lines, including explicit assumptions. A file edit may be unrelated. "
              "This comparison does not check ambient variables or imported dependencies or establish semantic equivalence.", "",
              *tracked(repo, book, old, new)]
    (out / "report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    with (out / "changes.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["ref", "kind", "printed_page", "before", "after", "declarations_changed", "notes_changed"])
        writer.writerows(changes)


def main():
    hub = subprocess.check_output(["gh", "api", f"repos/{HUB}/git/ref/heads/main", "--jq", ".object.sha"], text=True).strip()
    if not re.fullmatch("[a-f0-9]{40}", hub):
        raise ValueError("Invalid Hub revision")
    raw = f"https://raw.githubusercontent.com/{HUB}/{hub}/okf/generated/progress.md"
    book, expected = pin(subprocess.check_output(["curl", "-fsS", "--retry", "2", raw], text=True))
    with tempfile.TemporaryDirectory() as repo:
        git(repo, "init", "--bare", "--quiet")
        git(repo, "fetch", "--depth=1", "--no-tags", BOOK + ".git", audit.BOOK, book)
        report(hub, git(ROOT, "rev-parse", "HEAD").strip(), repo, book, expected, Path.cwd())


if __name__ == "__main__":
    main()
