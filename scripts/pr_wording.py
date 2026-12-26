"""Compare present-tense pull request references with public GitHub metadata."""
import difflib
import json
import re
import subprocess
from pathlib import Path

from findings import ORG, HUB

BOOK = "higher-topos-theory"
BASE = f"https://github.com/{ORG}"
REPOS = {HUB, BOOK, "lean-formalizations", "higher-algebra", "rzk-formalizations",
         "rzk-shott", "rzk-lean-core", "directed-type-theory", ".github"}
OPEN = r"(?:open|pending|draft|unmerged)"
# TeX wraps across lines and uses ~ as a nonbreaking space.
BOOK_PR = re.compile(r"\b(?:(?P<status>" + OPEN + r")[\s~]+)?Book[\s~]+PRs?[\s~]+"
                     r"(?P<numbers>\d+(?:(?:,\s*(?:and\s+)?|\s+and\s+)\d+)*)", re.I)
LINK = re.compile(r"\[[^\]\n]+\]\(" + re.escape(BASE) +
                  r"/([\w.-]+)/pull/([1-9]\d*)(?:#[\w.-]+)?\)")
AFTER = re.compile(r"^\s*(?:proposes?\b|(?:is |remains |still )?(?:" + OPEN + r"|under review)\b)"
                   r"|^[^.!?\n|]{0,70}?(?:,|;)\s*(?:still )?" + OPEN + r"\b", re.I)


def state(repo, number):
    data = json.loads(subprocess.check_output(
        ["gh", "api", f"repos/{ORG}/{repo}/pulls/{number}"], timeout=45))
    if (data["number"] != number or data["html_url"] != f"{BASE}/{repo}/pull/{number}"
            or data["state"] not in ("open", "closed") or type(data["merged"]) is not bool):
        raise ValueError("Unexpected pull request response")
    return "merged" if data["merged"] else data["state"]


def mentions(text, tex):
    for m in (BOOK_PR if tex else LINK).finditer(text):
        before = text[max(0, m.start()-22):m.start()]
        after = text[m.end():m.end()+90]
        if tex:
            if m["status"] or AFTER.search(after):
                yield m, [(BOOK, int(n)) for n in re.findall(r"\d+", m["numbers"])]
        elif m[1] in REPOS and (re.search(r"\b"+OPEN+r"\s*$", before, re.I) or AFTER.search(after)):
            yield m, [(m[1], int(m[2]))]


def check(files, lookup=state):
    """Suggest removal of a TeX status prefix only for an entirely merged group."""
    cache, warnings, patch = {}, [], []
    for path, text in files.items():
        tex = path.endswith(".tex")
        edits = []
        for match, keys in mentions(text, tex):
            for key in keys:
                if key not in cache:
                    cache[key] = lookup(*key)
                if cache[key] != "open":
                    repo, number = key
                    warnings.append(dict(path=path, line=text.count("\n", 0, match.start())+1,
                                         repo=repo, number=number, state=cache[key]))
            if tex and match["status"] and all(cache[k] == "merged" for k in keys):
                edits.append((match.start(), match.start()+len(match["status"])+1))
        corrected = text
        for start, end in reversed(edits):
            corrected = corrected[:start] + corrected[end:].lstrip(" \t~\n")
        patch.extend(difflib.unified_diff(text.splitlines(True), corrected.splitlines(True),
                                          fromfile="a/"+path, tofile="b/"+path))
    return warnings, "".join(patch)


def append_report(root, head, out, lookup=state):
    names = ["profile/finding/README.md", "profile/finding/findings.tex"]
    warnings, patch = check({name: (Path(root)/name).read_text(encoding="utf-8")
                             for name in names}, lookup)
    lines = ["", "## Pull request wording", "",
             "Check these references against the exact mounted revision. A merge alone cannot "
             "establish integration or the mathematical scope of a result.", ""]
    for item in warnings:
        repo, n = item["repo"], item["number"]
        line, path = item["line"], item["path"]
        lines.append(f"- [{repo} #{n}]({BASE}/{repo}/pull/{n}) · {item['state']} · "
                     f"[{path}:{line}]({BASE}/.github/blob/{head}/{path}#L{line})")
    if not warnings:
        lines.append("No stale status phrases detected.")
    if not patch:
        (out/"status.patch").unlink(missing_ok=True)
    if patch:
        (out/"status.patch").write_text(patch, encoding="utf-8")
        lines.extend(["", "The artifact includes a suggested patch to remove obsolete TeX prefixes. "
                      "Review the surrounding text and rebuild the PDF after applying it."])
    return "\n".join(lines)+"\n", warnings
