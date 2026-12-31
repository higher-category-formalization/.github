"""Read-only check for missing or stale public HCF outputs. Use a trusted profile checkout."""
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
import csv
import io
import json
import re
import subprocess
import tarfile

import finding_candidates as c
import findings

ROOT = Path(__file__).resolve().parents[1]
PROFILE = c.BASE + "/.github"
CHARTS = {"htt": "htt", "riehl-verity": "rv", "cisinski": "cisinski"}
REPORTS = ("findings", "findings-checks", "lane-queues", "reliability-live",
           "review-inbox", "shared-books", "synthetic-evidence")


def api(repo, path):
    return json.loads(subprocess.check_output(["gh", "api", f"repos/{c.ORG}/{repo}/{path}"], timeout=60))


def age(now, value):
    dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
    hours = (now - dt).total_seconds() / 3600
    if hours < -0.1:
        raise ValueError("Timestamp is in the future")
    return max(0, hours)


def schedule(text):
    match = re.findall(r"""(?m)^\s*- cron: ['"]\d+ (\*/\d+|\d+) \* \* \*['"]""", text)
    if len(match) != 1:
        raise ValueError("Inspect a changed refresh schedule")
    return int(match[0][2:]) if match[0].startswith("*/") else 24


def workflow_state(hours, status, runs, now):
    if status != "active":
        return "Disabled or missing", True
    # A PR test or a manual success cannot establish that the timer works.
    records = sorted((r for r in runs if r["event"] == "schedule" and r["head_branch"] == "main"
                      and r["status"] == "completed"), key=lambda r: r["created_at"], reverse=True)
    if not records:
        return "No completed scheduled run found", True
    last = records[0]
    lag = age(now, last["created_at"])
    state = last["conclusion"]
    if state not in {"success", "failure", "cancelled", "timed_out", "skipped", "stale", "neutral", "action_required"}:
        state = "unknown"
    late = lag > 2 * hours
    label = f"{state} · {lag:.1f} h ago" + (" · overdue" if late else "")
    return f"[{label}]({PROFILE}/actions/runs/{int(last['id'])})", late or state != "success"


def workflows(now, get=api, root=ROOT):
    registry = get(".github", "actions/workflows?per_page=100")
    if len(registry["workflows"]) != registry["total_count"]:
        raise ValueError("Incomplete workflow list")
    enabled = {w["path"]: w["state"] for w in registry["workflows"]}
    for name in REPORTS:
        path = ".github/workflows/" + name + ".yml"
        # The API can register a path from an open PR before it reaches main.
        if not (root/path).is_file():
            yield name, "Absent from this checkout", name == "findings"
            continue
        hours = schedule((root/path).read_text())
        state = enabled.get(path)
        runs = []
        if state == "active":
            query = f"actions/workflows/{name}.yml/runs?branch=main&event=schedule&per_page=15"
            runs = get(".github", query)["workflow_runs"]
        status, warn = workflow_state(hours, state, runs, now)
        yield f"[{name}]({PROFILE}/actions/workflows/{name}.yml) · {hours} h", status, warn


def percent(count, total):
    return "100%" if count == total else f"{min(count / total, 0.999):.1%}"


def plotted_values(chart):
    return re.findall(r'font-weight="bold">([\d.]+%)</text>', chart)


def ha_archive(pin):
    # One pinned archive avoids a GitHub API call for every item. Never unpack it to disk.
    url = f"https://codeload.github.com/{c.ORG}/higher-algebra/tar.gz/{c.revision(pin)}"
    return subprocess.check_output(["curl", "-fsS", "--retry", "2", "--max-time", "60", url], timeout=200)


def ha_counts(pin, data):
    root = f"higher-algebra-{pin}/"
    refs, states = [], {}
    with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as archive:
        for member in archive:
            if not member.isfile() or not member.name.startswith(root):
                continue
            name = member.name[len(root):]
            if name == "catalog/items.csv":
                lines = archive.extractfile(member).read().decode("utf-8-sig").splitlines(True)
                refs.extend(row["ref"] for row in csv.DictReader(lines, strict=True))
            elif name.startswith("metadata/") and name.endswith(".json"):
                item = json.load(archive.extractfile(member))
                ref = item["ref"]
                if (name != f"metadata/{ref}.json" or ref in states or
                        item["state"] not in {"unstarted", "draft", "reviewed", "linked", "verified"}):
                    raise ValueError("Invalid HA item metadata")
                states[ref] = item["state"]
    if not refs or not all(refs) or len(set(refs)) != len(refs) or not states.keys() <= set(refs):
        raise ValueError("Missing or inconsistent HA catalog")
    counts = Counter(states.values())
    return counts["reviewed"] + counts["linked"] + counts["verified"], counts["verified"], len(refs)


def ha_status(pin, counts, readme, progress, chart):
    reviewed, verified, total = counts
    link = f"{c.BASE}/higher-algebra/blob/{pin}/catalog/items.csv"
    section = progress.partition("## Higher Algebra in Lean\n")[2].split("\n## ", 1)[0]
    block = readme.partition("<!-- formalization-progress:start -->")[2].partition(
        "<!-- formalization-progress:end -->")[0]
    reviews = f"**{percent(reviewed, total)}** · {reviewed:,} / {total:,} items reviewed"
    proofs = f"**{percent(verified, total)}** · {verified:,} / {total:,} verified"
    ok = (all(field in section and field in block for field in (link, reviews, proofs)) and
          "](ha.svg)" in section and "](okf/generated/ha.svg)" in block and
          plotted_values(chart) == [percent(reviewed, total), percent(verified, total)])
    return f"[ha]({link}) · {reviewed:,}/{total:,} reviewed · {verified:,}/{total:,} verified", ok


def book_status(slug, pin, ledger, progress, chart):
    repo, path, digest = c.SOURCES[slug]
    counts = Counter(r["status"] for r in c.read_rows(ledger, digest).values())
    n, p, r = sum(counts.values()), counts["proved"], counts["reused"]
    rate = 100*(p+r)/n
    link = f"{c.BASE}/{repo}/blob/{pin}/{path}"
    if slug == "htt":
        progress = progress.partition("## Higher Topos Theory in Lean\n")[2].split("\n## ", 1)[0]
        summary = f"{p:,} proved · {r:,} reused · {counts['refuted']:,} refuted"
        row = summary in progress and f"**{rate:.1f}%** ({p+r:,} / {n:,})" in progress
    else:
        row = f"]({link}) — {p:,} proved · {r:,} reused / {n:,} ({rate:.2f}%)" in progress
    plotted = plotted_values(chart)
    if slug == "htt" or counts["refuted"] or counts["excluded"]:
        resolved = p + r + counts["refuted"] + counts["excluded"]
        row = row and f"**{percent(resolved, n)}** · {resolved:,} / {n:,} items resolved" in progress
        labels = plotted == [percent(resolved, n)] and f">Lean proof coverage {rate:.1f}%</text>" in chart
    else:
        labels = plotted == [f"{rate:.1f}%", f"{100*p/n:.1f}%"]
    ok = link in progress and row and f"]({CHARTS[slug]}.svg)" in progress and labels
    return f"[{slug}]({link}) · {p+r:,}/{n:,} covered · {counts['refuted']} refuted", ok


def guide_counts(root=ROOT):
    overview = (root/"profile/FINDINGS.md").read_text()
    guides = set(findings.SOURCES) | set(findings.IMPLEMENTATIONS)
    seen = set()
    for slug in sorted(guides):
        page = (root/"profile/finding"/(slug+".md")).read_text()
        rows = [line for line in page.splitlines() if line.startswith("| [")]
        urls = set()
        humans = 0
        for line in rows:
            issue, _, _, checks, credit = line.strip("| ").split(" | ")
            url = re.search(r"\]\((https://github\.com/higher-category-formalization/[\w.-]+/issues/\d+)\)", issue)
            if not url or url[1] in seen:
                raise ValueError(f"Invalid or repeated report in {slug}")
            if "*Auto*" in issue and (checks, credit) != ("—", "—"):
                raise ValueError("Automatic credit")
            seen.add(url[1])
            urls.add(url[1])
            humans += findings.human_outcome(checks, credit) is not None
        summary = [line for line in overview.splitlines() if f"](finding/{slug}.md)" in line]
        total = str(len(urls))
        if (not rows or len(summary) != 1 or summary[0].split("|")[-2].strip() != total
                or re.findall(r"^(?:[^|\n]*? · )?(\d+) preliminary reports?\b", page, re.M) != [total]
                or (slug in ("ha", "htt") and f"**{humans} of {total} {slug.upper()} reports**" not in overview)):
            raise ValueError(f"Findings count mismatch in {slug}")
    return len(guides), len(seen)


def report(now, get=api, read=c.raw, get_pins=c.pins, archive=ha_archive):
    hub, mounted = get_pins()
    base = f"{c.BASE}/{c.HUB}/blob/{hub}/okf/generated"
    lines = ["# HCF publication checks", "", f"{now:%Y-%m-%d %H:%M UTC} · [Hub {hub[:9]}]({base}/progress.md)",
             "", "## Refresh schedules", "", "| Report and interval | Last completed schedule on main |",
             "| --- | --- |"]
    flags = 0
    for name, status, warn in workflows(now, get):
        lines.append(f"| {name} | {status} |")
        flags += warn
    lines += ["", "A missing optional file may still be under review. A late run has missed two intervals.",
              "", "## Published counts", ""]
    pages, total = guide_counts()
    lines.append(f"- {pages} Findings guides agree with the overview ({total} report links).")
    progress = read(c.HUB, hub, "okf/generated/progress.md")
    pin = mounted["higher-algebra"]
    label, ok = ha_status(pin, ha_counts(pin, archive(pin)), read(c.HUB, hub, "README.md"),
                          progress, read(c.HUB, hub, "okf/generated/ha.svg"))
    lines.append(f"- {label} · " + ("README, dashboard and chart agree" if ok else "**check HA progress**"))
    flags += not ok
    for slug, (repo, path, _) in c.SOURCES.items():
        chart = read(c.HUB, hub, "okf/generated/" + CHARTS[slug]+".svg")
        label, ok = book_status(slug, mounted[repo], read(repo, mounted[repo], path), progress, chart)
        lines.append(f"- {label} · " + ("dashboard and chart agree" if ok else "**check dashboard and chart**"))
        flags += not ok
    queues = json.loads(read(c.HUB, hub, "okf/generated/issue-progress.json"))
    lag = age(now, queues["as_of"])
    if lag > 24:
        print("::warning::The dated Hub queue snapshot is over one day old. Check live issue labels.")
    lines += [f"- [Hub queue snapshot]({base}/issue-progress.json) · {lag:.1f} h old. "
              "Use live labels for assignment decisions." + (" **Older than one day.**" if lag > 24 else ""),
              "", "## Child repositories", "",
              "A difference can be intentional. Inspect the comparison before drawing conclusions about integration.",
              "", "| Repository | Hub pin | Child main | Comparison |", "| --- | --- | --- | --- |"]
    for repo, pin in sorted(mounted.items()):
        head = c.revision(get(repo, "git/ref/heads/main")["object"]["sha"])
        url = f"{c.BASE}/{repo}"
        diff = "Same" if head == pin else f"[Diff]({url}/compare/{pin}...{head})"
        lines.append(f"| {repo} | [{pin[:8]}]({url}/tree/{pin}) | [{head[:8]}]({url}/tree/{head}) | {diff} |")
    return "\n".join(lines) + "\n", flags


if __name__ == "__main__":
    result, flags = report(datetime.now(timezone.utc))
    Path("publication-health.md").write_text(result, encoding="utf-8")
    if flags:
        print(f"::warning::{flags} refresh or chart checks need attention. See the summary.")
