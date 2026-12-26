"""Manual Lane E planning aid. No CI integration, public output or merge decisions."""
import argparse
from collections import defaultdict
from datetime import datetime, timezone
from functools import cache
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import re
import subprocess

ORG = "higher-category-formalization"
BOOK = "higher-topos-theory"
HUB = "synthetic-and-analytic-higher-categories"
PUBLIC = "https://github.com/" + ORG
PREFLIGHT = "f0223d936fe4440888dcce2f0c21428f06b2e996ee831f89eae7028cf147e303"
COVERED = {"proved", "reused"}
STATES = COVERED | {"planned", "blocked", "refuted"}


def sha(value):
    if not re.fullmatch(r"[0-9a-f]{40}", value):
        raise ValueError("Use full commit IDs")
    return value


def api(repo, path):
    return json.loads(subprocess.check_output(["gh", "api", f"repos/{ORG}/{repo}/{path}"], timeout=60))


def preflight(book):
    """Reuse only the reviewed helper in the operator's local Book checkout."""
    path = book / "tools/batch_preflight.py"
    if hashlib.sha256(path.read_bytes()).hexdigest() != PREFLIGHT:
        raise ValueError("Check the local Book preflight version against the documented revision")
    spec = importlib.util.spec_from_file_location("batch_preflight", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def snapshot():
    hub = sha(api(HUB, "git/ref/heads/main")["object"]["sha"])
    pin = api(HUB, "contents/external/higher-topos-theory?ref=" + hub)
    if pin["type"] != "submodule":
        raise ValueError("Missing Book gitlink")
    base = sha(api(BOOK, "git/ref/heads/main")["object"]["sha"])
    pulls = {}
    for page in range(1, 101):
        items = api(BOOK, f"pulls?state=open&sort=created&direction=asc&per_page=100&page={page}")
        if not isinstance(items, list):
            raise ValueError("Incomplete PR response")
        for row in items:
            n = row["number"]
            if n in pulls or row["state"] != "open":
                raise ValueError("PR list changed during collection")
            pulls[n] = dict(head=sha(row["head"]["sha"]), draft=row["draft"], target=row["base"]["ref"])
        if len(items) < 100:
            return hub, sha(pin["sha"]), base, pulls
    raise ValueError("Incomplete PR scan")


@cache
def evidence(url):
    """Resolve exact public links, never request an arbitrary address from a file."""
    root = re.escape(PUBLIC)
    m = re.fullmatch(root + rf"/({HUB}|{BOOK})/(issues|pull)/(\d+)#issuecomment-(\d+)", url)
    if m:
        item = api(m[1], "issues/comments/" + m[4])
    else:
        m = re.fullmatch(root + rf"/{BOOK}/pull/(\d+)#pullrequestreview-(\d+)", url)
        if not m:
            raise ValueError("Use a direct Book review or a Hub or Book comment")
        item = api(BOOK, f"pulls/{m[1]}/reviews/{m[2]}")
    if item["html_url"] != url or item.get("state", "COMMENTED") not in {"COMMENTED", "APPROVED"}:
        raise ValueError("Missing or superseded evidence")
    return item


def check_record(p, base, number, head, record, required):
    if not record:
        return ["no confirmed intake record"]
    reasons = []
    if record.get("base") != base or record.get("head") != head:
        reasons.append("refresh intake for current base and head")
    if record.get("confirmed") is not True:
        reasons.append("scope or prerequisites unconfirmed")
    if not required.issubset(set(record.get("parents", []))):
        reasons.append("Git parent missing from handoff")
    reviewed = sha(record["reviewed"])
    if reviewed != head:
        diffs = list(p.changes(reviewed, head))
        kinds = sorted({p.review_hint(key, delta) for key, delta in diffs})
        reasons.append("changed since review · " + (", ".join(kinds) or "new commit with identical tree"))
    pr = f"{PUBLIC}/{BOOK}/pull/{number}"
    review = evidence(record["review"])
    linked = re.compile(re.escape(pr) + r"(?!\d)")
    if not (record["review"].startswith(pr + "#") or linked.search(review["body"])):
        reasons.append("review does not identify the PR")
    recorded = review.get("commit_id")
    if (recorded and recorded != reviewed) or (not recorded and reviewed not in review["body"]):
        reasons.append("missing reviewed SHA")
    if not record.get("handoff"):
        return reasons + ["no matching handoff"]
    stage = evidence(record["handoff"])["body"]
    if head not in stage or not linked.search(stage):
        reasons.append("handoff lacks exact head or PR")
    live = api(BOOK, f"pulls/{number}")
    if (live["head"]["sha"] != head or live["state"] != "open" or live["draft"]
            or live["mergeable"] is not True or live["mergeable_state"] != "clean"):
        reasons.append("conflict, pending check or changed head")
    return reasons


def population(p, revision):
    rows = p.ledger(p.git("rev-parse", sha(revision) + ":" + p.LEDGER))
    if len(rows) != 1730 or any(r["status"] not in STATES or not re.fullmatch(
            r"[1-7A](?:\.\d+){3}", ref) for ref, r in rows.items()):
        raise ValueError("Check the Book edition and denominator")
    return rows


def validate(old, new):
    if old.keys() != new.keys() or any(
            any(row[k] != new[ref][k] for k in ("ref", "kind", "subsection", "pdf_page", "printed_page"))
            for ref, row in old.items()):
        raise ValueError("Source population changed")


def covered(rows):
    return {ref for ref, row in rows.items() if row["status"] in COVERED}


def count(n, total):
    return f"{n:,}/{total:,} ({n/total:.2%})"


def freeze(p, url, landed):
    """Retrospective check of a declared, parent-first frozen manifest."""
    text = evidence(url)["body"]
    ids = re.search(r"Book base \x60([a-f0-9]{40})\x60, candidate \x60([a-f0-9]{40})\x60, "
                    r"tree \x60([a-f0-9]{40})\x60", text)
    block = re.search(r"<summary>(\d+) exact heads, parents first</summary>(.*?)</details>", text, re.S)
    if not ids or not block:
        raise ValueError("Use the link to the frozen, parent-first manifest")
    base, candidate, tree = ids.groups()
    heads = re.findall(r"\[Book (\d+)\]\(" + re.escape(PUBLIC + "/" + BOOK) +
                       r"/pull/\1\) \x60([a-f0-9]{40})\x60", block[2])
    if (len(set(n for n, _ in heads)) != int(block[1]) or len(heads) != int(block[1]) or not heads
            or p.git("rev-parse", candidate + "^{tree}") != tree
            or p.git("merge-base", base, candidate) != base):
        raise ValueError("Incomplete or inconsistent freeze")
    if p.git("rev-parse", sha(landed) + "^1") != base:
        raise ValueError("Use the integration commit directly on this base")
    log = set(p.git("rev-list", f"{base}..{candidate}").splitlines())
    if any(h not in log for _, h in heads):
        raise ValueError("A listed head is absent from the frozen candidate")
    remaining = {h for _, h in heads}
    for _, h in heads:
        remaining.discard(h)
        if remaining.intersection(p.git("rev-list", f"{base}..{h}").splitlines()):
            raise ValueError("Manifest lists a descendant before its parent")
    old, proposal, actual = [population(p, rev) for rev in (base, candidate, landed)]
    validate(old, proposal)
    validate(old, actual)
    sets = [covered(rows) for rows in (old, proposal, actual)]
    return ["## Retrospective comparison", "",
            f"[Frozen handoff]({url}) · {len(heads)} exact inputs · base {base} · candidate {candidate} · landed {landed}",
            "", "This uses the frozen candidate after the fact. It does not measure forecast accuracy.",
            "", *[f"- {label} · {count(len(refs), len(old))}" for label, refs in zip(
                ("Before", "Candidate", "Landed"), sets)],
            f"- Added {len(sets[2]-sets[0])} · removed {len(sets[0]-sets[2])} · "
            f"coverage disagreements {len(sets[1] ^ sets[2])} · different ledger rows "
            f"{sum(proposal[k] != actual[k] for k in old)}", ""]


def summarize(rows, proposed, reasons, parents):
    """Count each reference once. Keep ambiguity out of the estimate."""
    variants = defaultdict(list)
    for n, delta in proposed.items():
        for ref, target in delta.items():
            variants[ref].append((n, target))
    for ref, group in variants.items():
        if any(t != group[0][1] for _, t in group):
            for n, _ in group:
                reasons[n].append("competing versions of " + ref)
    # A held parent also holds descendants, including non-Git dependencies.
    ready = set()
    while True:
        new = {n for n in proposed if not reasons[n] and parents[n] <= ready} - ready
        if not new:
            break
        ready.update(new)
    for n in proposed.keys() - ready:
        missing = parents[n] - ready
        if missing:
            reasons[n].append("unresolved parents " + ", ".join(map(str, sorted(missing))))
    updates = {k: v for n in ready for k, v in proposed[n].items()}
    original = covered(rows)
    final = covered({**rows, **updates})
    return ready, variants, final - original, original - final


def report(p, state, intake):
    hub, pin, base, pulls = state
    old, rows = population(p, pin), population(p, base)
    validate(old, rows)
    total = len(rows)
    main = covered(rows)
    lines = ["# Lane E · internal planning estimate", "",
             f"Observed {datetime.now(timezone.utc):%d %b %Y at %H:%M UTC}", "",
             f"- [Hub {hub[:7]}]({PUBLIC}/{HUB}/tree/{hub}) · Book {pin} · {count(len(covered(old)), total)}",
             f"- [Book main]({PUBLIC}/{BOOK}/tree/{base}) · {base} · {count(len(main), total)}",
             f"- {len(pulls)} open PRs · {sum(pr['draft'] for pr in pulls.values())} drafts",
             "", "Only complete proved and reused items count. Refutations stay in the denominator. "
             "Provider work, stronger proofs, counterexamples and deduplication can matter without moving coverage. "
             "No queue decision, review or release authorization is implied.", ""]
    by_head = defaultdict(set)
    for n, pr in pulls.items():
        by_head[pr["head"]].add(n)
    reasons, parents, proposed = defaultdict(list), {}, {}
    ambiguous = defaultdict(list)
    for n, pr in pulls.items():
        head = pr["head"]
        if pr["draft"]:
            reasons[n].append("draft")
        if pr["target"] != "main":
            reasons[n].append("non-main target")
        if len(by_head[head]) > 1:
            reasons[n].append("shared head")
        record = intake.get(str(n))
        delta = proposed[n] = {}
        parents[n] = set()
        try:
            history = set(p.git("rev-list", f"{base}..{head}").splitlines())
            if not history:
                reasons[n].append("already on main")
                continue
            git_parents = set().union(*(by_head[h] for h in history & by_head.keys())) - {n}
            parents[n] = git_parents | set((record or {}).get("parents", []))
            bases = p.git("merge-base", "--all", base, head).splitlines()
            if len(bases) != 1:
                reasons[n].append("ambiguous merge base")
                # A criss-cross history can make old main edits appear to be reversions.
                # Surface uncovered references at the tip without attributing a delta.
                tip = population(p, head)
                validate(rows, tip)
                for ref in covered(tip) - main:
                    ambiguous[ref].append(n)
                continue
            for (path, ref), (before, after, *_) in p.touched(base, head).items():
                if path != p.LEDGER:
                    continue
                if not ref or not before or not after or ref not in rows:
                    raise ValueError("ledger population changed")
                if any(rows[ref][key] != after[key] for key in p.FIELDS[:5]) or after["status"] not in STATES:
                    raise ValueError("ledger identity changed")
                if rows[ref] == after:
                    continue
                if rows[ref] != before:
                    reasons[n].append("main also edited " + ref)
                    if before["status"] == after["status"] != rows[ref]["status"]:
                        continue
                if after["status"] in COVERED and (before["status"] == "refuted"
                        or not after["lean_declarations"].strip() or not after["notes"].strip()):
                    reasons[n].append("inspect evidence or correction for " + ref)
                delta[ref] = after
            reasons[n].extend(check_record(p, base, n, head, record, git_parents))
        except (subprocess.CalledProcessError, KeyError, ValueError, SystemExit) as exc:
            reasons[n].append("incomplete data · " + type(exc).__name__)
    ready, variants, gains, losses = summarize(rows, proposed, reasons, parents)
    lines += ["## Scoped estimate", ""]
    if ready:
        lines.append(f"{count(len(main)+len(gains)-len(losses), total)} · {len(ready)} documented inputs · "
                     f"+{len(gains)} / −{len(losses)}.")
    else:
        lines.append("Unavailable. No confirmed input set was supplied that passed the filters. "
                     "This says nothing about how many PRs have been reviewed elsewhere.")
    lines += ["", "## Distinct proposed coverage transitions", "",
              "Multiple heads can include the same inherited row. Held entries contribute nothing to the estimate.",
              "", "| HTT | On main | Proposed | PRs | Included change |", "| --- | --- | --- | --- | --- |"]
    for ref, group in sorted(variants.items()):
        if all((ref in main) == (t["status"] in COVERED) for _, t in group):
            continue
        statuses = ", ".join(sorted({t["status"] for _, t in group}))
        ids = ", ".join(f"#{n}" for n, _ in group)
        change = "+1" if ref in gains else "−1" if ref in losses else "held"
        lines.append(f"| {ref} | {rows[ref]['status']} | {statuses} | {ids} | {change} |")
    if ambiguous:
        lines += ["", "## Ambiguous ancestry", "",
                  "These heads differ from main. Multiple merge bases prevent attribution. "
                  "No contribution or regression is inferred from these differences.", ""]
        for ref, numbers in sorted(ambiguous.items()):
            lines.append(f"- {ref} · " + ", ".join(f"#{n}" for n in numbers))
    lines += ["", "## Inputs and exclusions", ""]
    for n, pr in sorted(pulls.items()):
        note = " · ".join(dict.fromkeys(reasons[n])) or "included for planning only"
        edits = ("unknown" if "incomplete data" in note or "ambiguous merge base" in note else str(len(proposed[n])))
        depends = ", ".join(f"#{k}" for k in sorted(parents[n]))
        if depends:
            note += " · parents " + depends
        lines.append(f"- [#{n}]({PUBLIC}/{BOOK}/pull/{n}) · {pr['head']} · ledger edits {edits} · {note}")
        record = intake.get(str(n), {})
        for key in ("review", "handoff"):
            link = record.get(key, "")
            if re.fullmatch(re.escape(PUBLIC) + r"/[a-z-]+/(?:issues|pull)/\d+#[a-z-]+\d+", link):
                lines.append(f"  - [{key.title()}]({link})")
    return lines


def main():
    if os.environ.get("CI") or os.environ.get("GITHUB_ACTIONS"):
        raise SystemExit("Local operator report only")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--book", type=Path, required=True)
    parser.add_argument("--intake", type=Path)
    parser.add_argument("--compare", nargs=2, metavar=("HANDOFF_URL", "LANDED_SHA"))
    args = parser.parse_args()
    p = preflight(args.book.resolve())
    state = snapshot()
    records = json.loads(args.intake.read_text()) if args.intake else {}
    lines = report(p, state, records)
    if args.compare:
        lines += ["", *freeze(p, *args.compare)]
    if state != snapshot():
        raise SystemExit("Book, Hub or open heads changed during collection. Retry on the new inputs.")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
