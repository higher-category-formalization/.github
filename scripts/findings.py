"""Build the Findings overview, reading guides and issue index."""
from collections import Counter
from dataclasses import dataclass
import json
import re
import subprocess
import unicodedata
from pathlib import Path
from urllib.parse import urlencode

import finding_candidates
import source_reports

ORG = "higher-category-formalization"
HUB = "synthetic-and-analytic-higher-categories"
PAGE = Path(__file__).resolve().parents[1] / "profile/FINDINGS.md"
ISSUES = PAGE.with_name("FINDINGS-ISSUES.md")
GUIDE = PAGE.parent / "finding/README.md"
SOURCES = {
    "htt": "HTT", "riehl-verity": "Riehl–Verity", "cisinski": "Cisinski",
    "synthetic-category-theory": "Synthetic Category Theory", "ha": "HA", "papers": "Papers",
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
    "Source correction": ("erratum", "errata", "source correction", "source clarification", "source scope"),
}


def search(query, *, merged=False):
    """Fail closed on partial results, including GitHub's 1,000-result cap."""
    found = {}
    kind = "is:pr is:merged" if merged else "is:issue"
    for page in range(1, 11):
        params = urlencode(dict(q=f"org:{ORG} is:public {kind} {query}",
                                sort="created", order="asc", per_page=100, page=page))
        data = json.loads(subprocess.check_output(["gh", "api", "search/issues?" + params]))
        if data["incomplete_results"] or data["total_count"] > 1000:
            raise RuntimeError(f"Incomplete GitHub search for {query}")
        for item in data["items"]:
            if ("pull_request" in item) != merged:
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
    records.update(search('label:"finding"'))
    records.update(search('in:title "finding"'))
    for words in TOPICS.values():
        records.update(search("in:title " + " OR ".join(f'"{w}"' for w in words)))
    return records


def topic(repo, item):
    title = item["title"].lower()
    labels = {label["name"].lower() for label in item["labels"]}
    category = next((name for name, words in TOPICS.items()
                     if any(word in title for word in words)), None)
    if "finding" in labels or source_reports.FINDING.search(title):
        return "Finding"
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
    "Jacob Lurie — Higher Algebra": "ha",
    "Jacob Lurie — Higher Topos Theory": "htt",
    "Emily Riehl and Dominic Verity — Elements of ∞-Category Theory": "riehl-verity",
    "Denis-Charles Cisinski — Higher Categories and Homotopical Algebra": "cisinski",
    "Cisinski, Cnossen and Walde — Synthetic Category Theory, Vol. I": "synthetic-category-theory",
}
BOOK_TITLES = json.loads(Path(__file__).with_name("book_titles.json").read_text(encoding="utf-8"))
BOOK_TITLES["ha"] = json.loads((PAGE.parent.parent / "data/books/ha.json").read_text(encoding="utf-8"))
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
    automatic: bool = False


def book_path(passage):
    """Use the first two levels of a book reference, including appendix exercises."""
    match = source_reports.REF.search(passage)
    if not match:
        raise ValueError(f"Missing book section in {passage!r}")
    chapter, section, *_ = match[1].split(".")
    unit = "Chapter" if chapter.isdigit() else "Appendix"
    return (f"{unit} {chapter}", f"Section {chapter}.{section}")


def titles_for(slug, number, location):
    """Use the cited editions, with the book's reference edition for undated rows."""
    book = BOOK_TITLES[slug]
    # n.0 is a sorting key for introductory items, not a printed section.
    if number in book.get("chapter_openings", ()):
        chapter = number.partition(".")[0]
        return {book["edition"]: f"Chapter introduction (before Section {chapter}.1)"}
    dates = re.findall(r"\b\d{4}-\d{2}-\d{2}\b", location.partition("<br>")[2])
    default = book["titles"].get(number)
    return {date: book["variants"].get(date, {}).get(number, default)
            for date in dates or [book["edition"]]}


def book_headings(entries):
    """Group by number first. Only distinguish editions when their titles differ."""
    by_heading = {}
    for entry in entries:
        if entry.slug not in BOOK_TITLES:
            continue
        for heading in entry.path:
            number = heading.split()[-1]
            by_heading.setdefault((entry.slug, heading), {}).update(
                titles_for(entry.slug, number, entry.location))
    labels = {}
    for key, versions in by_heading.items():
        titles = set(versions.values())
        if len(titles) == 1:
            title = next(iter(titles))
        else:
            title = " / ".join(f"{name} ({date})" for date, name in sorted(versions.items()) if name)
        # HTT calls its single appendix simply "Appendix".
        slug, heading = key
        if heading.split()[-1] in BOOK_TITLES[slug].get("chapter_openings", ()):
            labels[key] = title
        elif title:
            labels[key] = f"{heading} — {title}"
    return labels


def edition_pages(edition, pages):
    """Keep each printed page beside its edition even for parallel citations."""
    editions = edition.split(" / ")
    spans = pages.removesuffix(" respectively").split(" / ")
    if len(editions) != len(spans):
        raise ValueError(f"Ambiguous edition and page pairs: {edition} / {pages}")
    lines = []
    for date, span in zip(editions, spans):
        if span.isdigit():
            span = "p. " + span
        elif re.fullmatch(r"\d+–\d+", span):
            span = "pp. " + span
        lines.append(f"{date} · {span}")
    return "<br>".join(lines)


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
            subheads = [repo]
            location = code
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
                elif slug != "ha":
                    # The HA guide keeps the original page-specific PDF link.
                    edition = re.sub(r"^\[Author(?:’s)? PDF, ([0-9-]+)\]\([^)]+\)$", r"\1", edition)
                location = f"{passage}<br>{edition_pages(edition, page)}"
            if slug in BOOKS.values():
                # An explicit editorial section can cover multiple cited passages.
                # Older tables have only a chapter heading or no heading at all.
                section_title = subheads[-1] if subheads and subheads[-1].startswith("Section ") else None
                subheads = book_path(section_title or location.partition("<br>")[0])
        else:
            raise ValueError(f"Choose a source or implementation for {issue}")
        yield Entry(slug, tuple(subheads), key, issue, location, report, checks, credit, outcome)


def table_header(column, description="Report"):
    return [f"| Issue | {column} | {description} | Checks | Checked by |",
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


def heading_lines(depth, heading, label, occurrences):
    """Preserve number-only bookmarks, including duplicate numbers across books."""
    anchor = heading_id(heading)
    suffix = occurrences[anchor]
    occurrences[anchor] += 1
    if suffix:
        anchor += f"-{suffix}"
    alias = [f'<a id="{anchor}"></a>', ""] if label != heading else []
    return [*alias, "#" * depth + " " + label, ""]


def destination(report, repo=HUB):
    if report.slug in BOOKS.values():
        return book_path(report.ref)
    if report.slug == "papers":
        return (report.location.split(" · ", 1)[0],)
    # Issues opened on the Hub need not specify the target repository.
    return ("Hub reports" if repo == HUB else repo,)


def catalog(guide, records):
    """An editorial row always replaces the automatic row for the same repository and issue."""
    entries = list(guide_rows(guide))
    listed = {e.key for e in entries}
    pending = {}
    for key, item in sorted(records.items()):
        repo, number = key
        if key in listed or key in TRANSCRIPT_ONLY or not topic(repo, item):
            continue
        slug, report = source_reports.extract(item, repo)
        url = f"https://github.com/{ORG}/{repo}/issues/{number}"
        path = destination(report, repo) if report else ()
        # Do not invent a title or assign a section absent from the cited edition.
        if report and slug in BOOK_TITLES:
            section = path[-1].split()[-1]
            if not all(titles_for(slug, section, report.location).values()):
                report = None
        if report:
            label = f"#{number}" if repo == HUB else f"{repo} #{number}"
            entries.append(Entry(slug, path, key, f"[{label}]({url})<br>*Auto*",
                                 report.location, report.text, "—", "—", None, automatic=True))
        elif slug:
            name = "Hub" if repo == HUB else repo
            title = safe_title(item["title"], keep_tag=True)
            pending.setdefault(slug, []).append(f"- [{name} #{number}]({url}) · `{title}`")
    return entries, pending


def passage_order(entry):
    """Within each section, put numbered items in source order, preserving ties."""
    if entry.slug not in BOOK_TITLES:
        return ()
    match = source_reports.REF.search(entry.location.partition("<br>")[0])
    if match and match[1].split(".")[-1].isdigit():
        return (0, *(int(n) for n in match[1].split(".")[2:]))
    # Roman-numbered exercises follow the numbered statements.
    page = re.search(r"\bpp?\. (\d+)", entry.location)
    return (1, int(page[1]) if page else 0)


def ordered_groups(slug, groups):
    """Use the same book order in the individual pages and the combined issue index."""
    if slug not in BOOKS.values():
        return groups

    def section_order(path):
        chapter, _, section = path[-1].split()[-1].partition(".")
        # Sort 2 before 10 in both numbered chapters and lettered appendices.
        if chapter.isdigit():
            return (0, int(chapter), int(section or 0))
        return (1, chapter, int(section or 0))

    return {path: groups[path] for path in sorted(groups, key=section_order)}


def render_pages(text, entries, pending, candidates=()):
    """Project the shared catalog into one Markdown file per reading route."""
    headings = book_headings(entries)
    suggestions = {}
    for slug, line in candidates:
        if slug not in SOURCES and slug not in IMPLEMENTATIONS:
            raise ValueError("Unknown destination")
        suggestions.setdefault(slug, []).append(line)
    pages = {slug: {} for slug in (*SOURCES, *IMPLEMENTATIONS)}
    for entry in sorted(entries, key=passage_order):
        depth = 2 if entry.slug in BOOKS.values() else 1
        if len(entry.path) < depth or not all(entry.path):
            raise ValueError(f"Missing report category for {entry.key}")
        pages[entry.slug].setdefault(entry.path, []).append(entry)
    titles = {slug: name for name, slug in {**BOOKS, **CODE}.items()}
    titles["papers"] = "Papers"
    references = re.findall(r"^\[[^]]+\]: .+$", text, re.M)
    code_refs = re.findall(r"^- \*\*.+?\*\* \(#\d+\) .+$", text, re.M)
    rendered = {}
    for slug, groups in pages.items():
        if not groups:
            raise ValueError(f"Missing guide section for {slug}")
        groups = ordered_groups(slug, groups)
        author, _, title = titles[slug].rpartition(" — ")
        count = sum(len(entries) for entries in groups.values())
        automatic = sum(e.automatic for reports in groups.values() for e in reports)
        nav = ["[All findings](../FINDINGS.md)", "[Reading the checks](../FINDINGS.md#reading-the-checks)",
               "[How to add your check](../REVIEW.md#ask-an-ai-to-record-your-check)"]
        byline = [author] if author else []
        if slug == "ha":
            byline.append("Printed pages")
            nav += ["[Check an HA passage](../REVIEW-HA.md)", "[Detailed notes](../../data/entries/ha)",
                    f"[Lean catalog](https://github.com/{ORG}/higher-algebra/blob/main/catalog/items.csv)"]
        elif slug == "htt":
            byline.append("IAS edition of April 9, 2017 (printed page numbers)")
            nav += ["[Check an HTT passage](../REVIEW.md)", "[Review pilot](../audit/README.md)"]
        elif slug in ("riehl-verity", "cisinski"):
            ledger = "rv" if slug == "riehl-verity" else "cisinski"
            byline.append("Printed pages, with edition dates where available")
            nav.append(f"[Lean ledger](https://github.com/{ORG}/lean-formalizations/blob/main/docs/ledgers/{ledger}.csv)")
        byline.append("1 preliminary report" if count == 1 else f"{count} preliminary reports")
        if automatic:
            byline[-1] += f" ({automatic} automatic)"
        lines = ["<!-- Generated by scripts/findings.py from profile/finding/README.md. -->",
                 f"# {title}", "", " · ".join(nav), "", " · ".join(byline), ""]
        if slug == "papers":
            lines += ['<a id="jacob-lurie--higher-algebra"></a>', "",
                      "See the [Higher Algebra reading guide](ha.md) for Jacob Lurie’s book.", ""]
        top = list(dict.fromkeys(path[0] for path in groups if path))
        if len(top) > 1 and slug in BOOK_TITLES:
            lines += [f"- [{headings.get((slug, h), h)}](#{heading_id(h)})" for h in top]
            lines.append("")
        elif len(top) > 1:
            lines += [" · ".join(f"[{h.partition(' — ')[0]}](#{heading_id(h)})" for h in top), ""]
        occurrences = Counter()
        previous = ()
        for path, entries in groups.items():
            for i, heading in enumerate(path):
                if path[:i + 1] != previous[:i + 1]:
                    label = headings.get((slug, heading), heading)
                    lines += heading_lines(i + 2, heading, label, occurrences)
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
        if slug in pending:
            lines += ["## Issues awaiting classification", "", "<details>",
                      "<summary>Show issues excluded from the report count</summary>", "",
                      "These issues need more context or cover several passages.", "",
                      *pending[slug], "", "</details>", ""]
        if slug in suggestions:
            lines += ["## Evidence awaiting review", "", "<details>",
                      f"<summary>Review candidates ({len(suggestions[slug])}) · excluded from counts</summary>", "",
                      "Ledger links flag missing passage numbers. Declaration names and merged PR titles "
                      "are search results and can overlap existing reports. A merged PR may still await "
                      "integration. No check or credit is inferred.", "",
                      *suggestions[slug], "", "</details>", ""]
        body = "\n".join(lines)
        refs = [s for s in references if s.split(":", 1)[0] in body]
        if refs:
            body += "\n" + "\n".join(refs) + "\n"
        rendered[slug] = body
    return rendered


def overview(entries):
    """Count each report once. Only editorial entries carry evidence."""
    counts = Counter(e.slug for e in entries)
    if not counts["htt"]:
        raise ValueError("Missing HTT reports in the reading guide")

    lines = [
        "# Findings from Formalization", "",
        "These preliminary reports describe missing hypotheses, gaps in proofs and unexpected behavior "
        "in proof checkers. Follow an issue number to read the argument.", "",
        '<a id="reading-guides"></a><a id="source-texts"></a>', "",
        "| Books and papers | Authors | Reports |",
        "| --- | --- | ---: |",
    ]
    for name, slug in BOOKS.items():
        author, title = name.split(" — ", 1)
        lines.append(f"| [{title}](finding/{slug}.md) | {author} | {counts[slug]} |")
    lines += [
        f"| [Papers](finding/papers.md) | Various authors | {counts['papers']} |", "",
        '<a id="formalization-and-implementation"></a>', "",
        "| Implementation | Reports |",
        "| --- | ---: |",
    ]
    for slug, label in IMPLEMENTATIONS.items():
        lines.append(f"| [{label}](finding/{slug}.md) | {counts[slug]} |")

    readings = []
    for slug in ("ha", "htt"):
        if not counts[slug]:
            continue
        human = Counter(e.outcome for e in entries if e.slug == slug and e.outcome)
        results = " · ".join(f"{human[k]} {k}" for k in OUTCOMES if human[k])
        readings.append(f"**{sum(human.values())} of {counts[slug]} {SOURCES[slug]} reports**"
                        + (f" ({results})" if results else ""))
    lines += [
        "", "## Reading the checks", "",
        "Rows marked *Auto* summarize a linked issue. They count as reports and carry no verification credit. "
        "A page marked *(ledger)* is the start of the numbered item. A proof may continue on later pages. "
        "The [editorial guide](finding/README.md) takes precedence when it covers the same issue.", "",
        "The **Checks** column links to evidence for the specific claim reviewed. A dash means the field has no public record.", "",
        "- **Machine** links to a formal check of a specific proof, counterexample or test case.",
        "- **Independent** links to a separate review or reproduction, which may use AI.",
        "- **Human** means a reader compared the report with the cited edition. "
        "Readers can choose to appear under **Checked by**. "
        "[How to record your check, with an optional AI template](REVIEW.md#ask-an-ai-to-record-your-check).", "",
        "Readers have checked " + " and ".join(readings) + " against the source. "
        "These selected checks cannot establish an overall accuracy rate.", "",
        "[Check an HA passage](REVIEW-HA.md) · [Check an HTT passage](REVIEW.md) · [HTT review pilot](audit/README.md) · "
        f"[Notes on proposed errata (PDF)](https://github.com/{ORG}/.github/blob/main/profile/finding/findings.pdf)", "",
        '<a id="automatic-issue-search"></a><a id="unclassified"></a>', "",
        "[Related GitHub issues](FINDINGS-ISSUES.md)",
    ]
    return "\n".join(lines) + "\n"


def render_issues(records, entries):
    """Keep the title and label search separate from the reading guides."""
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

    headings = book_headings(entries)
    grouped = {}
    titles = {slug: name for name, slug in {**BOOKS, **CODE}.items()}
    for e in sorted(entries, key=passage_order):
        if e.key in rows:
            link, category, title = rows.pop(e.key)
            location = e.location.replace("](#", f"](finding/{e.slug}.md#")
            if e.automatic:
                link += "<br>*Auto*"
            row = f"| {link}<br>{category} | {location} | `{safe_title(title)}` | {e.checks} | {e.credit} |"
            path = e.path if e.slug == "papers" else (titles[e.slug], *e.path)
            grouped.setdefault(e.slug, {}).setdefault(path, []).append(row)
    lines = [
        "# Related GitHub issues", "",
        "[Findings](FINDINGS.md) · "
        f"[Source reports on GitHub](https://github.com/{ORG}/{HUB}/issues?q=is%3Aissue%20label%3Asource%3Aerratum)", "",
        "This search uses issue titles and labels. A match or a closed issue alone does not confirm a report. "
        "The [editorial guide](finding/README.md) supplies all evidence and credit. "
        "Rows marked *Auto* also appear in their respective reading guides.",
    ]
    if rows:
        # Preserve source tags such as [RV] here. Only a guide entry assigns evidence.
        lines.extend(["", "## Issues outside the guides", "", *table_header("Topic", "Issue title")])
        for link, category, title in rows.values():
            lines.append(f"| {link} | {category} | `{safe_title(title, keep_tag=True)}` | — | — |")
    occurrences = Counter()
    for section, pages in (("Source texts", SOURCES), ("Formalization and implementation", IMPLEMENTATIONS)):
        if not grouped.keys() & pages.keys():
            continue
        lines.extend(["", f"## {section}"])
        for slug, label in pages.items():
            if slug not in grouped:
                continue
            lines.extend(["", "<details>", f"<summary>{label} · matching issues</summary>", ""])
            previous = ()
            for path, entries in ordered_groups(slug, grouped[slug]).items():
                for i, heading in enumerate(path):
                    if path[:i + 1] != previous[:i + 1]:
                        label = headings.get((slug, heading), heading)
                        lines.extend(heading_lines(i + 3, heading, label, occurrences))
                previous = path
                lines.extend(table_header("Code" if slug in IMPLEMENTATIONS else "Passage", "Issue title"))
                lines.extend(entries)
                lines.append("")
            lines.append("</details>")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    guide = GUIDE.read_text(encoding="utf-8")
    records = collect()
    entries, pending = catalog(guide, records)
    leads = finding_candidates.candidates(entries, guide, search)
    pages = render_pages(guide, entries, pending, leads)
    index = overview(entries)
    issues = render_issues(records, entries)
    for slug, page in pages.items():
        (GUIDE.parent / f"{slug}.md").write_bytes(page.encode("utf-8"))
    PAGE.write_bytes(index.encode("utf-8"))
    ISSUES.write_bytes(issues.encode("utf-8"))
