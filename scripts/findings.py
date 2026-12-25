"""Generate the entire public findings index from GitHub issues."""
import json
import re
import subprocess
import unicodedata
from pathlib import Path
from urllib.parse import urlencode

ORG = "higher-category-formalization"
HUB = "synthetic-and-analytic-higher-categories"
PAGE = Path("profile/FINDINGS.md")
GUIDE = Path(__file__).resolve().parents[1] / "profile/finding/README.md"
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


def safe_title(title):
    # Render untrusted Markdown, mentions, URLs and HTML as literal code.
    clean = "".join(" " if unicodedata.category(c) in ("Cc", "Cf") else c for c in title)
    clean = re.sub(r"^\[[^]]+\]\s*", "", " ".join(clean.split())) or "Untitled"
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


def render(records):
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
        rows[repo, number] = (link, category, safe_title(item["title"]))
    if not rows:
        raise RuntimeError("Refusing to replace the findings index with an empty result")

    groups = {}
    headings = []
    htt = None
    evidence = {}
    human = {outcome: 0 for outcome in OUTCOMES}
    htt_count = 0
    for line in GUIDE.read_text(encoding="utf-8").splitlines():
        if line.startswith("##"):
            depth = len(line.split()[0])
            headings = headings[:depth - 2] + [line]
            if line.endswith("— Higher Topos Theory"):
                htt = headings
        elif line.startswith("| ["):
            # Only the first cell identifies the issue. Reports can cite other issues.
            issue, *details, _, checks, credit = line.strip("| ").split(" | ")
            match = re.search(rf"https://github\.com/{ORG}/([^/]+)/issues/(\d+)\)", issue)
            if not match:
                raise ValueError(f"Invalid guide issue: {issue}")
            key = match[1], int(match[2])
            if key in evidence:
                raise ValueError(f"Duplicate guide issue: {issue}")
            outcome = human_outcome(checks, credit)
            evidence[key] = checks, credit
            if htt and headings[:2] == htt:
                htt_count += 1
                if outcome:
                    human[outcome] += 1
                location, = details
                if "<br>IAS p" not in location or ".pdf" in line.lower():
                    raise ValueError(f"Use printed IAS pages for {issue}")
                column = "Passage"
            elif len(details) == 3:
                edition, passage, page = details
                location = f"{passage}<br>{edition} · {page}"
                column = "Passage"
            else:
                repo, code = details
                location = code.replace("](#", "](finding/README.md#") + f"<br>{repo}"
                column = "Code"
            if key not in rows:
                continue
            groups.setdefault(tuple(headings), (column, []))[1].append((key, location))

    # New issues can precede the guide. Use only explicit HTT passage numbers.
    indexed = {key for _, entries in groups.values() for key, _ in entries}
    if htt:
        for key, (_, _, title) in rows.items():
            if key in indexed:
                continue
            passage = re.search(r"\bHTT\s+(?:(?:Lemma|Proposition|Remark|Corollary|Example|Definition|Theorem|Prop\.)\s+)?([1-7A])\.(\d+)\.\d+\.\d+\b", title)
            if passage:
                chapter, section = passage.groups()
                parent = "Appendix A" if chapter == "A" else f"Chapter {chapter}"
                path = (*htt, f"#### {parent}", f"##### Section {chapter}.{section}")
                groups.setdefault(path, ("Passage", []))[1].append((key, passage[0]))

    def section_order(path):
        if htt and list(path[:2]) == htt:
            chapter, section = path[-1].split()[-1].split(".")
            return (0, chapter == "A", chapter, int(section))
        return (1,)  # Preserve editorial order for other works and implementations.

    def table_header(column):
        return ["", f"| Issue | {column} | Report | Checks | Checked by |",
                "| --- | --- | --- | --- | --- |"]

    tables = []
    previous = ()
    for path in sorted(groups, key=section_order):
        column, entries = groups[path]
        for i, heading in enumerate(path):
            if path[:i + 1] != previous[:i + 1]:
                tables.extend(["", heading])
        tables.extend(table_header(column))
        previous = path
        for key, location in entries:
            link, category, title = rows.pop(key)
            checks, credit = evidence.get(key, ("—", "—"))
            tables.append(f"| {link}<br>{category} | {location} | `{title}` | {checks} | {credit} |")
    if rows:
        tables.extend(["", "## Unclassified", *table_header("Topic")])
        tables.extend(f"| {link} | {category} | `{title}` | — | — |" for link, category, title in rows.values())

    return "\n".join([
        "# Findings from Formalization",
        "",
        "> **Preliminary reports.** A search match or closed issue alone provides no confirmation.",
        "> Each check covers only the claim described in its linked evidence.",
        "",
        "**Machine** = formal check · **Independent** = separate review, possibly AI-assisted · "
        "**Human** = comparison with the cited source by a person. "
        "**Checked by** gives optional public credit. A dash means no entry is recorded. "
        "[How to read the checks](finding/README.md#reading-the-checks)",
        "",
        f"**HTT source checks in the [reading guide](finding/README.md#jacob-lurie--higher-topos-theory)** "
        f"· {sum(human.values())} of {htt_count} reports checked by a person "
        f"· {' · '.join(f'{count} {label}' for label, count in human.items())}. "
        "These checks cover selected reports. They cannot establish the accuracy of all reports.",
        "",
        "This index lists search matches. The guide also includes reports outside the search. "
        "IAS page numbers refer to the printed April 9, 2017 edition. New reports may await page references.",
        "Topics are assigned automatically. For context or corrections, follow the issue link",
        "and include the edition and page where relevant.",
        "",
        f"[Notes on proposed errata (PDF)](https://github.com/{ORG}/.github/blob/main/profile/finding/findings.pdf) · "
        f"[Browse source reports](https://github.com/{ORG}/{HUB}/issues?q=is%3Aissue%20label%3Asource%3Aerratum)",
        *tables,
        "",
    ])


if __name__ == "__main__":
    PAGE.write_bytes(render(collect()).encode("utf-8"))
