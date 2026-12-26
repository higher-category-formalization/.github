"""Build the per-source guides and the public index of matching GitHub issues."""
from collections import Counter
from dataclasses import dataclass
import json
import re
import subprocess
import unicodedata
from pathlib import Path
from urllib.parse import urlencode

ORG = "higher-category-formalization"
HUB = "synthetic-and-analytic-higher-categories"
PAGE = Path(__file__).resolve().parents[1] / "profile/FINDINGS.md"
GUIDE = PAGE.parent / "finding/README.md"
SOURCES = {
    "htt": "HTT", "riehl-verity": "Riehl–Verity", "cisinski": "Cisinski",
    "synthetic-category-theory": "Synthetic Category Theory", "papers": "Papers",
}
IMPLEMENTATIONS = {
    "lean-htt": "Lean (HTT)", "lean-shared": "Lean (shared)", "rzk-mrsk": "Rzk and mRsk",
    "lean-rzk-bridge": "Lean–Rzk bridge",
}
OUTCOMES = ("supported", "partial", "disputed", "inconclusive")
# The April 9, 2017 IAS edition of HTT already has the correct wording.
TRANSCRIPT_ONLY = {
    (HUB, 312),   # 2.1.2.5 requires i anodyne in the second alternative.
    (HUB, 1037),  # 2.2.4.1 evaluates both maps at x.
    (HUB, 1499),  # 2.2.5.2 calls the cube inclusion a trivial cofibration.
}
TOPICS = {
    "Counterexample": ("counterexample", "false as stated"),
    "Assumptions": ("missing hypothesis", "missing assumption", "missing hypotheses"),
    "Rzk checker": ("unsound", "soundness regression", "rzk regression", "rzk bug"),
    "Source correction": ("erratum", "errata", "source correction"),
}


def search(query):
    """Fail closed on partial results, including GitHub's 1,000-result cap."""
    found = {}
    for page in range(1, 11):
        params = urlencode(dict(q=f"org:{ORG} is:public is:issue {query}",
                                sort="created", order="asc", per_page=100, page=page))
        data = json.loads(subprocess.check_output(["gh", "api", "search/issues?" + params]))
        if data["incomplete_results"] or data["total_count"] > 1000:
            raise RuntimeError(f"Incomplete GitHub search for {query}")
        for item in data["items"]:
            if "pull_request" in item:
                continue
            prefix = f"https://api.github.com/repos/{ORG}/"
            repo = item["repository_url"].removeprefix(prefix)
            if not re.fullmatch(r"[A-Za-z0-9_.-]+", repo) or repo in (".", ".."):
                raise ValueError("Unexpected repository in search")
            key = (repo, int(item["number"]))
            found[key] = item
        if len(found) == data["total_count"]:
            return found
        if len(data["items"]) < 100:
            break
    raise RuntimeError(f"Inconsistent GitHub search for {query}")


def collect():
    records = search('label:"source:erratum"')
    for words in TOPICS.values():
        records.update(search("in:title " + " OR ".join(f'"{w}"' for w in words)))
    return records


def topic(repo, item):
    title = item["title"].lower()
    labels = {label["name"].lower() for label in item["labels"]}
    category = next((name for name, words in TOPICS.items()
                     if any(word in title for word in words)), None)
    if category is None and "source:erratum" not in labels:
        return None  # GitHub search can also return approximate matches.
    if category == "Counterexample" and (
        repo == "rzk-lean-core" or "rzk" in title or "track 05" in title
    ):
        return "Rzk checker"
    return category or "Source correction"


def safe_title(title, *, keep_tag=False):
    # Render untrusted Markdown, mentions, URLs and HTML as literal code.
    clean = "".join(" " if unicodedata.category(c) in ("Cc", "Cf") else c for c in title)
    clean = " ".join(clean.split()) or "Untitled"
    if not keep_tag:
        clean = re.sub(r"^\[[^]]+\]\s*", "", clean) or "Untitled"
    return clean.translate(str.maketrans({"`": "′", "|": "｜", "<": "＜", ">": "＞", "\\": "＼"}))


def human_outcome(checks, credit):
    outcomes = []
    for check in checks.split("<br>"):
        if check == "—":
            continue
        match = re.fullmatch(r"\[(Machine|Independent|Human · ([a-z]+))\]\(https://[^\s)]+\)", check)
        if not match:
            raise ValueError(f"Invalid evidence link: {check}")
        if match[2]:
            outcomes.append(match[2])
    if len(outcomes) > 1 or (outcomes and outcomes[0] not in OUTCOMES):
        raise ValueError(f"Expected one human disposition per report: {checks}")
    if credit != "—" and not outcomes:
        raise ValueError("Public credit requires a human source check")
    return outcomes[0] if outcomes else None


# Match the actual guide headings. A mention of another source in a report
# (e.g. Riehl–Shulman or Cisinski–Cnossen–Walde) cannot change ownership.
BOOKS = {
    "Jacob Lurie — Higher Topos Theory": "htt",
    "Emily Riehl and Dominic Verity — Elements of ∞-Category Theory": "riehl-verity",
    "Denis-Charles Cisinski — Higher Categories and Homotopical Algebra": "cisinski",
    "Cisinski, Cnossen and Walde — Synthetic Category Theory, Vol. I": "synthetic-category-theory",
}
CODE = {"Lean (HTT Book)": "lean-htt", "Lean (Shared library)": "lean-shared",
        "Rzk and mRsk": "rzk-mrsk", "Lean–Rzk bridge": "lean-rzk-bridge"}


@dataclass(frozen=True)
class Entry:
    slug: str
    path: tuple[str, ...]
    key: tuple[str, int]
    issue: str
    location: str
    report: str
    checks: str
    credit: str
    outcome: str | None


def guide_rows(text):
    seen = set()
    headings = []
    for line in text.splitlines():
        if line.startswith("##"):
            depth = len(line.split()[0])
            headings = headings[:depth - 2] + [line.lstrip("# ")]
        if not line.startswith("| ["):
            continue
        # Only the first cell identifies the report. Summaries can cite other issues.
        issue, *details, report, checks, credit = line.strip("| ").split(" | ")
        match = re.fullmatch(rf"\[#(\d+)\]\(https://github\.com/{ORG}/([^/]+)/issues/\1\)", issue)
        if not match or len(headings) < 2:
            raise ValueError(f"Invalid guide issue: {issue}")
        key = match[2], int(match[1])
        if key in seen:
            raise ValueError(f"Duplicate guide issue: {issue}")
        seen.add(key)
        outcome = human_outcome(checks, credit)
        section, title, *subheads = headings
        if section == "Formalization and implementation":
            slug = CODE[title]
            repo, code = details
            location = f"{code}<br>{repo}"
        elif section == "Source texts":
            slug = BOOKS.get(title, "papers")
            if slug == "htt":
                location, = details
                if "<br>IAS p" not in location or ".pdf" in line.lower():
                    raise ValueError(f"Use printed IAS pages for {issue}")
            else:
                edition, passage, page = details
                if slug == "papers":
                    subheads = [title, *subheads]
                else:
                    # Keep the edition on the row, even when two reports use different versions.
                    edition = re.sub(r"^\[Author(?:’s)? PDF, ([0-9-]+)\]\([^)]+\)$", r"\1", edition)
                    if page.isdigit():
                        page = "p. " + page
                    elif re.fullmatch(r"\d+–\d+", page):
                        page = "pp. " + page
                    if not subheads and slug == "riehl-verity":
                        appendix = re.search(r"\b([A-F])\.\d+\.", passage)
                        if appendix:
                            subheads = [f"Appendix {appendix[1]}"]
                location = f"{passage}<br>{edition} · {page}"
        else:
            raise ValueError(f"Choose a source or implementation for {issue}")
        yield Entry(slug, tuple(subheads), key, issue, location, report, checks, credit, outcome)


def table_header(column):
    return [f"| Issue | {column} | Report | Checks | Checked by |",
            "| --- | --- | --- | --- | --- |"]


def page_link(text, slug):
    """Resolve local references after moving rows out of the combined guide."""
    def link(match):
        anchor = match[1]
        target = {"lean-htt-book": "lean-htt.md", "lean-shared-library": "lean-shared.md"}
        if anchor in target:
            return f"]({target[anchor]})"
        if anchor == "code-references":
            return match[0]
        if anchor.startswith("section-") and slug in IMPLEMENTATIONS:
            return f"](htt.md#{anchor})"
        return match[0] if slug == "htt" else f"](README.md#{anchor})"
    return re.sub(r"\]\(#([^)]+)\)", link, text)


def heading_id(title):
    return re.sub(r"[^\w -]", "", title.lower()).replace(" ", "-")


def pending_by_source(records, listed):
    """Only explicit book tags can suggest a destination. They confer no review status."""
    matches = {}
    for repo, number in sorted(records, key=lambda k: (k[0], -k[1])):
        if (repo, number) in listed or (repo, number) in TRANSCRIPT_ONLY:
            continue
        item = records[repo, number]
        if not topic(repo, item):
            continue
        title = item["title"]
        lead = re.sub(r"^\[Source (?:erratum|scope|correction)\]\s*", "", title, flags=re.I)
        hint = re.match(r"^\[?(HTT|RV|Riehl[–-]Verity|Cisinski)(?=\]|\s)", lead, re.I)
        if hint:
            tag = hint[1].lower()
            slug = tag if tag in ("htt", "cisinski") else "riehl-verity"
            name = "Hub" if repo == HUB else repo
            link = f"[{name} #{number}](https://github.com/{ORG}/{repo}/issues/{number})"
            matches.setdefault(slug, []).append(f"- {link} · `{safe_title(title, keep_tag=True)}`")
    return matches


def render_pages(text, records=None):
    """Project the editorial guide into one Markdown file per reading route."""
    pages = {slug: {} for slug in (*SOURCES, *IMPLEMENTATIONS)}
    listed = set()
    for entry in guide_rows(text):
        listed.add(entry.key)
        pages[entry.slug].setdefault(entry.path, []).append(entry)
    pending = pending_by_source(records or {}, listed)
    titles = {slug: name for name, slug in {**BOOKS, **CODE}.items()}
    titles["papers"] = "Papers"
    references = re.findall(r"^\[[^]]+\]: .+$", text, re.M)
    code_refs = re.findall(r"^- \*\*.+?\*\* \(#\d+\) .+$", text, re.M)
    rendered = {}
    for slug, groups in pages.items():
        if not groups:
            raise ValueError(f"Missing guide section for {slug}")
        lines = ["<!-- Generated by scripts/findings.py from profile/finding/README.md. -->",
                 f"# {titles[slug]}", "",
                 "[All findings](../FINDINGS.md) · [Reading the checks](README.md#reading-the-checks) · "
                 "[Latest search matches](../FINDINGS.md#automatic-issue-search)", ""]
        if slug == "htt":
            lines += ["[Check one passage](../REVIEW.md) · [HTT pilot](../audit/README.md)", "",
                      "IAS refers to the April 9, 2017 edition. Use the printed page numbers.", ""]
        elif slug in ("riehl-verity", "cisinski"):
            ledger = "rv" if slug == "riehl-verity" else "cisinski"
            lines += ["Page numbers refer to the author's version cited in each issue. "
                      f"[Lean ledger](https://github.com/{ORG}/lean-formalizations/blob/main/docs/ledgers/{ledger}.csv)", ""]
        lines += ["Reports are preliminary. Each issue links to the argument and discussion.", ""]
        top = list(dict.fromkeys(path[0] for path in groups if path))
        if len(top) > 1:
            lines += [" · ".join(f"[{h.removesuffix(' — Cisinski')}](#{heading_id(h)})" for h in top), ""]
        if slug in pending:
            lines += ["**Search matches awaiting a guide entry** · Selected by title only. "
                      "These do not count toward the guide totals.", "", *pending[slug], ""]
        previous = ()
        for path, entries in groups.items():
            for i, heading in enumerate(path):
                if path[:i + 1] != previous[:i + 1]:
                    lines += ["#" * (i + 2) + " " + heading, ""]
            previous = path
            lines += table_header("Code" if slug in IMPLEMENTATIONS else "Passage")
            for e in entries:
                row = f"| {e.issue} | {e.location} | {e.report} | {e.checks} | {e.credit} |"
                lines.append(page_link(row, slug))
            lines.append("")
        if slug in IMPLEMENTATIONS:
            ids = {f"(#{e.key[1]})" for entries in groups.values() for e in entries if e.key[0] == HUB}
            local = [s for s in code_refs if any(key in s for key in ids)]
            if local:
                lines += ["## Code references", "", *local, ""]
        body = "\n".join(lines)
        refs = [s for s in references if s.split(":", 1)[0] in body]
        if refs:
            body += "\n" + "\n".join(refs) + "\n"
        rendered[slug] = body
    return rendered


def render(records, guide=None):
    rows = {}
    for repo, number in sorted(records, key=lambda k: (k[0], -k[1])):
        if (repo, number) in TRANSCRIPT_ONLY:
            continue
        item = records[repo, number]
        category = topic(repo, item)
        if not category:
            continue
        name = "Hub" if repo == HUB else repo
        link = f"[{name} #{number}](https://github.com/{ORG}/{repo}/issues/{number})"
        rows[repo, number] = (link, category, item["title"])
    if not rows:
        raise RuntimeError("Refusing to replace the findings index with an empty result")

    grouped = {}
    counts = Counter()
    human = Counter()
    titles = {slug: name for name, slug in {**BOOKS, **CODE}.items()}
    for e in guide_rows(GUIDE.read_text(encoding="utf-8") if guide is None else guide):
        counts[e.slug] += 1
        if e.slug == "htt" and e.outcome:
            human[e.outcome] += 1
        if e.key in rows:
            link, category, title = rows.pop(e.key)
            location = e.location.replace("](#", f"](finding/{e.slug}.md#")
            row = f"| {link}<br>{category} | {location} | `{safe_title(title)}` | {e.checks} | {e.credit} |"
            path = e.path if e.slug == "papers" else (titles[e.slug], *e.path)
            grouped.setdefault(e.slug, {}).setdefault(path, []).append(row)
    if not counts["htt"]:
        raise ValueError("Missing HTT reports in the reading guide")

    def links(pages):
        return " · ".join(f"[{label}](finding/{slug}.md) ({counts[slug]})" for slug, label in pages.items())

    lines = [
        "# Findings from Formalization",
        "",
        "> **Preliminary reports.** A search match or closed issue alone provides no confirmation.",
        "> Each check covers only the claim described in its linked evidence.",
        "",
        "## Reading guides",
        "",
        "Choose a page for the passage and a summary. Counts include guide entries outside the automatic search.",
        "",
        "**Sources** · " + links(SOURCES),
        "",
        "**Implementation** · " + links(IMPLEMENTATIONS),
        "",
        "[How to read the checks](finding/README.md#reading-the-checks) · "
        "[Check a passage](REVIEW.md) · [HTT pilot](audit/README.md)",
        "",
        f"**HTT source checks** · {sum(human.values())} of {counts['htt']} reports checked by a person "
        f"· {' · '.join(f'{human[label]} {label}' for label in OUTCOMES)}. "
        "These checks cover selected reports. They cannot establish the accuracy of all reports.",
        "",
        f"[Notes on proposed errata (PDF)](https://github.com/{ORG}/.github/blob/main/profile/finding/findings.pdf) · "
        f"[Browse source reports](https://github.com/{ORG}/{HUB}/issues?q=is%3Aissue%20label%3Asource%3Aerratum)",
        "",
        "## Automatic issue search",
        "",
        "Topics are assigned automatically. Issues without a guide entry appear first, including implementation "
        "tasks. A maintainer adds passages and checks to the guides after review.",
    ]
    if rows:
        # Preserve source tags such as [RV] here. Only a guide entry assigns evidence.
        lines.extend(["", "### Unclassified", "", *table_header("Topic")])
        for link, category, title in rows.values():
            lines.append(f"| {link} | {category} | `{safe_title(title, keep_tag=True)}` | — | — |")
    for section, pages in (("Source texts", SOURCES), ("Formalization and implementation", IMPLEMENTATIONS)):
        if not grouped.keys() & pages.keys():
            continue
        lines.extend(["", f"## {section}"])
        for slug, label in pages.items():
            if slug not in grouped:
                continue
            lines.extend(["", "<details>", f"<summary>{label} · matching issues</summary>", ""])
            previous = ()
            for path, entries in grouped[slug].items():
                for i, heading in enumerate(path):
                    if path[:i + 1] != previous[:i + 1]:
                        lines.extend(["#" * (i + 3) + " " + heading, ""])
                previous = path
                lines.extend(table_header("Code" if slug in IMPLEMENTATIONS else "Passage"))
                lines.extend(entries)
                lines.append("")
            lines.append("</details>")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    guide = GUIDE.read_text(encoding="utf-8")
    records = collect()
    pages = render_pages(guide, records)
    index = render(records, guide)
    for slug, page in pages.items():
        (GUIDE.parent / f"{slug}.md").write_bytes(page.encode("utf-8"))
    PAGE.write_bytes(index.encode("utf-8"))
