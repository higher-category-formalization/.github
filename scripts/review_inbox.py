"""Triage public replies. Never infer a human verdict, authorship or consent."""
from collections import Counter, defaultdict
from dataclasses import dataclass
from datetime import datetime, timezone
import csv
import io
import json
from pathlib import Path
import re
import subprocess
from urllib.parse import urlencode

import audit
import findings

ROOT = Path(__file__).resolve().parents[1]
PROFILE = audit.ORG + ".github"
GUIDE = "profile/finding/README.md"
LABEL = "HCFBookCheck"
REPORT = re.compile(re.escape(audit.ORG) + r"([\w.-]+)/(issues|pull)/([1-9]\d*)")
# Lane E also uses "verdict" and "source check" in integration discussions.
# Keep low-signal replies accessible without raising them as human candidates.
REVIEW = re.compile(
    r"\bhuman source check\b|\bsource check against (?:the )?(?:IAS|HTT|HA|Higher Algebra|printed|original)\b"
    r"|\bI (?:have )?(?:checked|read|verified) (?:the |this )?(?:source|passage|IAS|original|HTT|HA|Higher Algebra)\b"
    r"|^\s*[*# -]*(?:verdict(?: \(choose one\))?|my reading)\s*[*: —-]+"
    r"(?:supported|partial|disputed|inconclusive)\b", re.I | re.M)


@dataclass(frozen=True)
class Row:
    claim: tuple
    outcome: str | None
    evidence: str | None
    links: tuple
    line: int
    slug: str = "htt"


def guide_rows(text, historical=False, slug="htt"):
    result = {}
    for number, line in enumerate(text.splitlines(), 1):
        if not line.startswith("| ["):
            continue
        cells = line.strip("| ").split(" | ")
        if historical and (len(cells) < 5 or "[Human · " not in cells[-2]):
            continue
        if historical:
            # In the editorial guide a source can span edition, passage and page cells.
            issue, *where, summary, checks, credit = cells
            if len(where) == 3:
                edition, loc, page = where
                edition = re.sub(r"^\[Author(?:’s)? PDF, ([0-9-]+)\]\([^)]+\)$", r"\1", edition)
                passage = loc + "<br>" + findings.edition_pages(edition, page)
            else:
                passage = where[-1]
        else:
            issue, passage, summary, checks, credit = cells
            if slug == "ha":
                # The public HA guide keeps the PDF link. History stores just the edition.
                passage = re.sub(r"\[Author PDF, ([0-9-]+)\]\([^)]+\)", r"\1", passage)
        match = re.fullmatch(r"\[(?:[\w.-]+ )?#(\d+)\]\((https://[^)]+)\)(<br>\*Auto\*)?", issue)
        target = REPORT.fullmatch(match[2]) if match else None
        if not target or target[2] != "issues" or target[3] != match[1] or match[2] in result:
            raise ValueError("Missing, invalid or repeated issue in guide")
        if match[3] and (checks, credit) != ("—", "—"):
            raise ValueError("Unexpected verification credit for an automatic row")
        outcome = findings.human_outcome(checks, credit)
        links = tuple(re.findall(r"\]\((https://[^\s)]+)\)", checks + " " + credit))
        human = re.search(r"\[Human · \w+\]\((https://[^\s)]+)\)", checks)
        # Relative links are rewritten when the combined guide is split by book.
        wording = re.sub(r"\[([^]]+)\]\([^)]+\)", r"\1", summary)
        result[match[2]] = Row((passage, wording), outcome, human[1] if human else None, links, number, slug)
    if not historical:
        counts = re.findall(r"^(?:[^|\n]*? · )?(\d+) preliminary reports?\b", text, re.M)
        if counts != [str(len(result))] or not result:
            raise ValueError(f"Missing reports in {slug}")
    return result


def all_guides(root=ROOT):
    rows = {}
    for slug in (*findings.SOURCES, *findings.IMPLEMENTATIONS):
        path = root / "profile/finding" / (slug + ".md")
        page = guide_rows(path.read_text(encoding="utf-8"), slug=slug)
        if rows.keys() & page.keys():
            raise ValueError("Repeated issue across guides")
        rows.update(page)
    return rows


def git(*args):
    return subprocess.check_output(["git", "-C", ROOT, *args], text=True)


def history():
    # Before separate book pages existed, the same reports lived in the editorial guide.
    for revision in git("log", "--reverse", "--topo-order", "--format=%H", "--", GUIDE).splitlines():
        yield revision, guide_rows(git("show", revision + ":" + GUIDE), historical=True)


def changed_claims(current, versions):
    """Compare against the first occurrence of each exact check in guide history.

    A merge can bring in an intervening revision without human check columns.
    """
    first = {}
    for revision, past in versions:
        for url, row in current.items():
            if row.evidence and url in past and past[url].evidence == row.evidence:
                first.setdefault(url, (revision, past[url].line, past[url].claim))
    return {url: (rev, line) for url, (rev, line, claim) in first.items() if current[url].claim != claim}


def api(*args):
    return json.loads(subprocess.check_output(["gh", "api", *args]))


def book_threads(fetch=api):
    # Optional marker for Book sample replies, which have no fixed discussion threads.
    found = set()
    for kind in ("issue", "pr"):
        before = len(found)
        for page in range(1, 11):
            query = f"org:{findings.ORG} is:public is:{kind} in:body,comments {LABEL}"
            params = urlencode(dict(q=query, per_page=100, page=page, sort="created", order="asc"))
            data = fetch("search/issues?" + params)
            if data["incomplete_results"] or data["total_count"] > 1000:
                raise ValueError("Incomplete search for Book comments")
            for item in data["items"]:
                url = item["html_url"]
                if not REPORT.fullmatch(url) or url in found:
                    raise ValueError("Invalid or duplicate search result")
                found.add(url)
            if len(found) - before == data["total_count"]:
                break
            if len(data["items"]) < 100:
                raise ValueError("Book search changed during pagination")
        else:
            raise ValueError("Incomplete Book search")
    return found


def discussions(urls, fetch=api):
    """Read public issues and PR conversations in small batches without requesting authors."""
    grouped = defaultdict(list)
    for url in sorted(urls):
        target = REPORT.fullmatch(url)
        if not target or target[1] in {".", ".."}:
            raise ValueError("Unexpected discussion URL")
        grouped[target[1]].append(url)
    for repo, pending in grouped.items():
        cursors, sizes, seen = {}, {}, set()
        while pending:
            batch, pending = pending[:12], pending[12:]
            fields = []
            for i, url in enumerate(batch):
                _, kind, number = REPORT.fullmatch(url).groups()
                obj = "issue" if kind == "issues" else "pullRequest"
                after = json.dumps(cursors.get(url))
                body = "body" if url not in cursors else ""
                fields.append(f"t{i}: {obj}(number:{number}) {{ url {body} createdAt lastEditedAt "
                              f"comments(first:50,after:{after}) {{ totalCount pageInfo {{ hasNextPage endCursor }} "
                              "nodes { url body createdAt lastEditedAt } } }")
            query = (f'query {{ repository(owner:"{findings.ORG}", name:"{repo}") {{ isPrivate '
                     + " ".join(fields) + " } }")
            data = fetch("graphql", "-f", "query=" + query)
            if data.get("errors") or data["data"]["repository"]["isPrivate"] is not False:
                raise ValueError("Public discussion query failed")
            for i, url in enumerate(batch):
                item = data["data"]["repository"][f"t{i}"]
                if not item or item["url"] != url:
                    raise ValueError("Missing or moved issue")
                if url not in cursors:
                    yield url, item
                comments = item["comments"]
                total = comments["totalCount"]
                expected, count = sizes.get(url, (total, 0))
                if total != expected:
                    raise ValueError("Comment count changed during collection")
                for reply in comments["nodes"]:
                    if not re.fullmatch(re.escape(url) + r"#issuecomment-\d+", reply["url"]) or reply["url"] in seen:
                        raise ValueError("Unexpected or duplicated comment")
                    seen.add(reply["url"])
                    count += 1
                    yield url, reply
                sizes[url] = total, count
                page = comments["pageInfo"]
                if page["hasNextPage"]:
                    if not page["endCursor"] or not comments["nodes"] or count >= total:
                        raise ValueError("Invalid comment page")
                    cursors[url] = page["endCursor"]
                    pending.append(url)
                elif count != total:
                    raise ValueError("Incomplete comments")


def register_data():
    files = [(audit.ROOT / name).read_text(encoding="utf-8")
             for name in ("sample.csv", "reviews.csv", "prior.csv")]
    audit.render(*files)
    sample = {(r["track"], r["id"]) for r in csv.DictReader(io.StringIO(files[0]))}
    fresh, prior = [audit.reviews(text, sample) for text in files[1:]]
    if {v[1] for v in fresh.values()} & {v[1] for v in prior.values()}:
        raise ValueError("Prior evidence cited as a fresh decision. Check the two registers.")
    return sample, fresh, prior


def short(url):
    repo, _, num = REPORT.fullmatch(url).groups()
    return f"[{'Hub' if repo == findings.HUB else repo} #{num}]({url})"


def render(sha, rows, versions, register, threads):
    sample, fresh, prior = register
    known = {v[1] for v in (*fresh.values(), *prior.values())}
    known.update(link for row in rows.values() for link in row.links)
    changes = changed_claims(rows, versions)
    intro = f"{PROFILE}/blob/{sha}/profile"
    counts = Counter(row.outcome for row in rows.values())
    todo, others, observed, edits, created = [], [], set(), {}, {}
    n = 0
    for url, item in threads:
        ref = item["url"]
        observed.add(ref)
        created[ref] = item["createdAt"]
        if item["lastEditedAt"]:
            edits[ref] = item["lastEditedAt"]
        if ref != url and url in rows:
            n += 1
        if ref in known:
            continue
        body = item["body"] or ""
        if re.search(rf"\b{LABEL}\b", body, re.I):
            targets = sorted(key for track, key in sample if track == "Book"
                             and re.search(rf"(?<![\d.]){re.escape(key)}(?!\.\d|\d)", body))
            reason = "Book marker · " + (", ".join(targets) or "check sample ID")
        elif url in rows and url != ref:
            if not REVIEW.search(body):
                others.append((url, ref))
                continue
            reason = "Possible source reading · " + rows[url].slug
        else:
            continue
        todo.append((item["lastEditedAt"] or item["createdAt"], url, ref, reason))

    lines = ["# Findings review inbox", "",
             f"Collected {datetime.now(timezone.utc):%d %b %Y, %H:%M UTC} · "
             f"[Guides {sha[:7]}]({intro}/FINDINGS.md) · [Reply format]({intro}/REVIEW.md) · "
             f"[Pilot rules]({intro}/audit/METHOD.md)", "",
             f"Read {n} public replies on {len(rows)} Findings issues. "
             "Unlinked means the exact URL is absent from the current checks, credit links and both pilot registers. "
             "Check the passage, edition, scope, prior involvement and consent before recording a decision by PR. "
             "No names or comment text are copied here.", "",
             f"## Possible replies to process ({len(todo)})", "",
             "The wording of a reply or a Book marker can trigger a flag. Automated replies can match. "
             "A link alone establishes neither authorship nor a verdict.", ""]
    for when, url, ref, reason in sorted(todo, reverse=True):
        lines.append(f"- {when[:10]} · {short(url)} · [Open message]({ref}) · {reason}")
    if not todo:
        lines.append("No unlinked messages matched the prompts.")
    follow = []
    for url, row in rows.items():
        evidence = row.evidence
        if not evidence:
            continue
        reasons = []
        if row.outcome != "supported":
            reasons.append(row.outcome)
        if url in changes:
            rev, line = changes[url]
            reasons.append(f"[earlier wording]({PROFILE}/blob/{rev}/{GUIDE}#L{line}) and "
                           f"[current wording]({intro}/finding/{row.slug}.md#L{row.line}) share the same check")
        if evidence.startswith(url + "#issuecomment-"):
            if evidence not in observed:
                reasons.append("linked comment unavailable")
            else:
                if evidence in edits:
                    reasons.append("linked comment has been edited")
                if edits.get(url, "") > created[evidence]:
                    reasons.append("issue edited after the linked reply")
        else:
            reasons.append("check evidence outside this discussion manually")
        if reasons:
            follow.append(f"- {short(url)} · " + " · ".join(reasons))
    groups = defaultdict(Counter)
    for row in rows.values():
        groups[row.slug][row.outcome] += 1
    breakdown = []
    for slug, label in {**findings.SOURCES, **findings.IMPLEMENTATIONS}.items():
        if slug in groups:
            total = sum(groups[slug].values())
            breakdown.append(f"| [{label}]({intro}/finding/{slug}.md) | {total - groups[slug][None]} | {total} |")
    lines += ["", f"## Recorded checks to inspect ({len(follow)})", "",
              "A wording change can be a correction already made. The earlier link points to the first guide "
              "entry found with the same evidence. Historical decisions remain intact.", "",
              *(follow or ["No changed wording or open questions detected on linked checks."]),
              "", "## Human readings across the guides", "",
              f"**{len(rows)-counts[None]} / {len(rows)}** reports with a human reading · "
              + " · ".join(f"{k} {counts[k]}" for k in findings.OUTCOMES),
              "", "| Guide | With a human reading | Reports |", "| --- | ---: | ---: |", *breakdown,
              "", f"<details><summary>Without a recorded human reading ({counts[None]})</summary>", "",
              " · ".join(short(url) for url, row in rows.items() if not row.outcome) or "None",
              "", "</details>", "", "## Fresh readings of the fixed HTT pilot samples", "",
              f"[Register]({intro}/audit/README.md) · Earlier evidence cannot count toward a fresh sample decision."]
    for track in audit.TRACKS:
        remaining = sorted(key for t, key in sample if t == track and (t, key) not in fresh)
        lines += ["", f"### {track} · {sum(t == track for t, _ in fresh)}/{audit.SIZE} fresh · "
                  f"{sum(t == track for t, _ in prior)} prior", "",
                  "Pending · " + (", ".join(remaining) or "none")]
        for (t, key), (outcome, link) in sorted(fresh.items()):
            if t == track and outcome not in ("matches", "supported"):
                lines.append(f"- [{key}]({link}) · {outcome}")
    lines += ["", f"<details><summary>Other unlinked replies ({len(others)})</summary>", "",
              "Check these for replies that did not follow the prompt. This list also includes implementation discussions.", ""]
    for url, ref in sorted(others, key=lambda pair: created[pair[1]], reverse=True):
        lines.append(f"- {created[ref][:10]} · {short(url)} · [Reply]({ref})")
    lines += ["", "</details>", "",
              "Coverage is limited to issue replies on the listed reports and publicly indexed Book markers "
              "in issue and PR discussions. Search can lag. Inline code reviews, unmarked Book replies elsewhere "
              "and private messages require separate handling."]
    return "\n".join(lines) + "\n"


def main():
    sha = git("rev-parse", "HEAD").strip()
    if git("rev-parse", "--is-shallow-repository").strip() != "false":
        raise ValueError("Full editorial history required")
    rows = all_guides()
    result = render(sha, rows, history(), register_data(), discussions(set(rows) | book_threads()))
    Path("review-inbox.md").write_text(result, encoding="utf-8")


if __name__ == "__main__":
    main()
