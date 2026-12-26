"""Public work-unit counts, kept separate from the Hub integration snapshot."""
from collections import Counter, defaultdict
from datetime import datetime, timedelta, timezone
import json
from pathlib import Path
import subprocess
from urllib.parse import urlencode

HUB = "higher-category-formalization/synthetic-and-analytic-higher-categories"
ISSUES = "https://github.com/" + HUB + "/issues"
LANES = {"rzk": "A · Rzk", "lean": "B · Lean", "core": "C · Core",
         "blueprint": "D · Blueprint", "integrator": "Integration (legacy)"}
STATES = ("ready", "claimed", "in-review", "blocked")


def github(path):
    return json.loads(subprocess.check_output(["gh", "api", f"repos/{HUB}/{path}"]))


def pages(get, path):
    seen = set()
    page = 1
    while True:
        rows = get(f"{path}&per_page=100&page={page}")
        if not isinstance(rows, list) or len(rows) > 100:
            raise ValueError("Incomplete GitHub page")
        for row in rows:
            n = row["number"]
            if not isinstance(n, int) or n <= 0 or n in seen:
                raise ValueError("Duplicate or invalid issue across pages. Retry the scan.")
            seen.add(n)
            if "pull_request" not in row:
                yield row
        if len(rows) < 100:
            return
        page += 1


def collect(now, get=github):
    # Follow the Hub's issue_progress.py windows. A later open row wins on reopen.
    query = "issues?labels=kind%3Awork-unit&sort=created&direction=asc&state="
    since = (now - timedelta(days=7)).strftime("%Y-%m-%dT%H:%M:%SZ")
    work = {}
    for state, suffix in [("closed", "&since=" + since), ("open", "")]:
        for row in pages(get, query + state + suffix):
            labels = {label["name"] for label in row["labels"]}
            if row["state"] != state or "kind:work-unit" not in labels:
                raise ValueError("Unexpected issue filter result")
            work[row["number"]] = (row, labels)
    if not work:
        raise ValueError("Empty work-unit scan")
    lanes, exceptions = defaultdict(Counter), {}
    for n, (row, labels) in work.items():
        if row["state"] == "closed":
            if row["state_reason"] != "completed" or "status:done" not in labels:
                continue
            age = now - datetime.fromisoformat(row["closed_at"].replace("Z", "+00:00"))
            if not timedelta() <= age < timedelta(days=7):
                continue
        owners = [t[5:] for t in labels if t.startswith("lane:")]
        if len(owners) != 1 or owners[0] not in LANES:
            exceptions[n] = "Check lane"
            continue
        counts = lanes[owners[0]]
        if row["state"] == "closed":
            counts["week"] += 1
            counts["day"] += int(age < timedelta(days=1))
            continue
        states = [t[7:] for t in labels if t.startswith("status:")]
        if len(states) != 1 or states[0] not in STATES:
            counts["check"] += 1
            exceptions[n] = LANES[owners[0]] + " · Check status"
        else:
            counts[states[0]] += 1
    return lanes, exceptions


def render(now, lanes, exceptions):
    rows = ["# HCF work queues", "",
            f"Checked **{now:%d %b %Y, %H:%M UTC}** · Scheduled every three hours. "
            f"Treat as stale after **{now + timedelta(hours=6):%d %b %Y, %H:%M UTC}**.", "",
            "[Latest runs](https://github.com/higher-category-formalization/.github/actions/workflows/lane-queues.yml) · "
            f"[Hub priorities](https://github.com/{HUB}#current-project-goals) · "
            f"[Integration snapshot](https://github.com/{HUB}/blob/main/okf/generated/progress.md#work-queues)", "",
            "Choose a count to inspect current open issues. A ready label can include paused work. "
            "Check ownership and pauses before claiming. Staging and Integration use separate batch records.", "",
            "| Lane | Ready | Claimed | In review | Blocked | Check status | Done 24h | Done 7d |",
            "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |"]
    for lane, name in LANES.items():
        c = lanes[lane]
        cells = [name]
        for state in STATES:
            q = urlencode({"q": f"is:issue is:open label:kind:work-unit label:lane:{lane} label:status:{state}"})
            cells.append(f"[{c[state]}]({ISSUES}?{q})")
        rows.append("| " + " | ".join(cells + [str(c[k]) for k in ("check", "day", "week")]) + " |")
    rows += ["", "Done counts include completed work units marked `status:done` during each rolling window. "
             "They exclude pull requests and duplicate or cancelled issues.", "",
             f"## Label checks ({len(exceptions)})", "",
             "An ambiguous or missing label needs a maintainer check. No assignment changes automatically.", ""]
    rows.extend(f"- [#{n}]({ISSUES}/{n}) · {reason}" for n, reason in sorted(exceptions.items()))
    return "\n".join(rows).rstrip() + "\n"


if __name__ == "__main__":
    stamp = datetime.now(timezone.utc).replace(microsecond=0)
    Path("report.md").write_text(render(stamp, *collect(stamp)), encoding="utf-8")
