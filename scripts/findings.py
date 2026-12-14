"""Refresh just the issue index in the organization profile, without publishing."""
import json
import re
import subprocess
import unicodedata
from pathlib import Path
from urllib.parse import urlencode

ORG = "higher-category-formalization"
HUB = "synthetic-and-analytic-higher-categories"
PAGE = Path("profile/FINDINGS.md")
START, END = "<!-- findings:start -->", "<!-- findings:end -->"
TOPICS = {
    "Counterexample": ("counterexample", "false as stated"),
    "Assumptions": ("missing hypothesis", "missing assumption", "missing hypotheses"),
    "Rzk checker": ("unsound", "soundness regression", "rzk regression", "rzk bug"),
    "Source correction": ("erratum", "errata", "source correction"),
}
# A closed issue may only document an edition check. Require a reviewed proof link.
SECTION = "higher-topos-theory/blob/0486af503fe2a06e676410ea7d1ad8bdc2ca0744/HigherToposTheory/Chapter2/SectionHomotopies.lean#L268-L276"
EVIDENCE = {
    (HUB, 355): ("Lean checked", SECTION),
    (HUB, 722): ("Lean checked", SECTION),
    (HUB, 625): ("Lean checked", "lean-formalizations/pull/381"),
    (HUB, 689): ("Regression tested", "rzk-lean-core/pull/33"),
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


def render(page, records):
    if page.count(START) != 1 or page.count(END) != 1 or page.index(START) > page.index(END):
        raise ValueError("Expected a single ordered pair of findings markers")
    rows = []
    for repo, number in sorted(records, key=lambda k: (k[0], -k[1])):
        item = records[repo, number]
        category = topic(repo, item)
        if not category:
            continue
        name = "Hub" if repo == HUB else repo
        link = f"[{name} #{number}](https://github.com/{ORG}/{repo}/issues/{number})"
        status = "Unverified"
        if (repo, number) in EVIDENCE:
            scope, path = EVIDENCE[repo, number]
            status = f"[{scope}](https://github.com/{ORG}/{path})"
        rows.append(f"| {link} | {category} | `{safe_title(item['title'])}` | {status} |")
    if not rows:
        raise RuntimeError("Refusing to replace the findings index with an empty result")
    table = ["| Issue | Topic | Report | Evidence |", "| --- | --- | --- | --- |", *rows]
    return page.split(START)[0] + START + "\n\n" + "\n".join(table) + "\n\n" + END + page.split(END)[1]


if __name__ == "__main__":
    previous = PAGE.read_text(encoding="utf-8")
    updated = render(previous, collect())
    if updated != previous:
        PAGE.write_text(updated, encoding="utf-8")
