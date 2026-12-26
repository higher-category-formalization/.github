"""Look for overlooked public evidence at one Hub revision. Never create a verdict."""
import csv
import hashlib
import io
import json
import re
import subprocess
from urllib.parse import quote

import source_reports as sr

ORG = "higher-category-formalization"
HUB = "synthetic-and-analytic-higher-categories"
BASE = f"https://github.com/{ORG}"
BOOK = "higher-topos-theory"
SHARED = "lean-formalizations"
CORE = "rzk-lean-core"
ROUTES = {**sr.REPOSITORY, CORE: "rzk-mrsk", "higher-algebra": "papers",
          "directed-type-theory": "papers"}
# Digest the ordered reference, kind, subsection and page coordinates only.
SOURCES = {
    "htt": (BOOK, "docs/ledger.csv", "8459134f65a3dec736131290e76b7a832268c63e86fc4935371ace251193ab3a"),
    "riehl-verity": (SHARED, "docs/ledgers/rv.csv", "8ac785955ea7b283eee2776a339441535af8ad95e602703a584c45a5945db02a"),
    "cisinski": (SHARED, "docs/ledgers/cisinski.csv", "08f8e02841743168932384508a209cbc93ad604ce74000cc616013a3cd45c45d"),
}
FIELDS = ["ref", "kind", "subsection", "pdf_page", "printed_page", "status", "lean_declarations", "notes"]
SIGNAL = re.compile(r"(?:^|[._-])(?:counterexample|refuted?|refutation|unsound|not_printed|"
                    r"false_as_stated|erratum)(?:$|[._-])", re.I)
QUERY = 'in:title "counterexample" OR "refute" OR "refutation" OR "false as stated" OR "unsound" OR "finding"'


def revision(value):
    if not re.fullmatch("[0-9a-f]{40}", value):
        raise ValueError("Expected a fixed Git revision")
    return value


def api(path):
    return json.loads(subprocess.check_output(["gh", "api", f"repos/{ORG}/{HUB}/{path}"], timeout=60))


def raw(repo, sha, path):
    url = f"https://raw.githubusercontent.com/{ORG}/{repo}/{revision(sha)}/{path}"
    return subprocess.check_output(["curl", "-fsS", "--retry", "2", "--max-time", "45", url],
                                   timeout=150).decode("utf-8-sig")


def pins(get=api):
    sha = revision(get("git/ref/heads/main")["object"]["sha"])
    children = get(f"contents/external?ref={sha}")
    result = {}
    for item in children:
        name = item["name"]
        if name not in ROUTES:
            continue
        pin = revision(item["sha"])
        if item.get("html_url") != f"{BASE}/{name}/tree/{pin}" or name in result:
            raise ValueError("Unexpected Hub mount")
        result[name] = pin
    if result.keys() != ROUTES.keys():
        raise ValueError("Missing Hub mount")
    return sha, result


def read_rows(data, digest):
    reader = csv.DictReader(io.StringIO(data, newline=""), strict=True)
    if reader.fieldnames != FIELDS:
        raise ValueError("Unexpected ledger columns")
    rows = {}
    coords = []
    line = reader.line_num + 1
    for row in reader:
        if (row.keys() != set(FIELDS) or None in row.values() or row["ref"] in rows or
                row["status"] not in {"planned", "blocked", "proved", "reused", "refuted"}):
            raise ValueError("Invalid ledger entry")
        coords.append([row[k] for k in FIELDS[:5]])
        rows[row["ref"]] = dict(row, line=line)
        line = reader.line_num + 1
    if hashlib.sha256(json.dumps(coords).encode()).hexdigest() != digest:
        raise ValueError("Incomplete ledger or changed edition")
    return rows


def references(location, rows):
    """Count explicit references only, including abbreviated ranges and suffix lists."""
    text = sr.plain(location.partition("<br>")[0])
    for m in sr.REF.finditer(text):
        if re.search(r"\b(before|after)\s+(?:\w+\.?\s+)?$", text[:m.start()], re.I):
            continue
        start, end = m.groups()
        if start not in rows:
            continue
        prefix, n = start.rsplit(".", 1)
        tail = text[m.end():]
        while True:
            yield prefix + "." + n
            if end and "." in end:
                other, end = end.rsplit(".", 1)
                if other != prefix:
                    break
            if end and n.isdigit() and end.isdigit() and 0 < int(end) - int(n) < len(rows):
                for i in range(int(n) + 1, int(end) + 1):
                    yield f"{prefix}.{i}"
            match = re.match(r"(?:\(\w+\))?\s*,\s*\.(\d+)(?:\s*[-–—]\s*\.?(\d+))?(?![\w.])", tail)
            if not match:
                break
            n, end = match.groups()
            tail = tail[match.end():]


def missing(slug, rows, entries, pin):
    repo, path, _ = SOURCES[slug]
    found = {n for e in entries if e.slug == slug for n in references(e.location, rows)}
    for ref, row in rows.items():
        if row["status"] == "refuted" and ref not in found:
            edition = "IAS " if slug == "htt" else sr.LEDGERS[slug][1] + " · "
            yield (f"- [Ledger · {ref}]({BASE}/{repo}/blob/{pin}/{path}?plain=1#L{row['line']})"
                   f" · {edition}p. {row['printed_page']} · `refuted` with no matching report number")


def route(repo, source):
    if repo == CORE and re.search(r"\b(?:bridge|semantics)\b", source, re.I):
        return "lean-rzk-bridge"
    return ROUTES[repo]


def declarations(inventory, mounted, editorial):
    """Group explicit negative names by file. Neither a hit nor an omission is a proof."""
    seen = set()
    for info in inventory["repos"]:
        repo = info["name"]
        if repo not in mounted or repo in seen:
            raise ValueError("Unexpected inventory repository")
        seen.add(repo)
        prefix = f"external/{repo}/"
        for lang in ("lean", "rzk"):
            files = info[lang + "_files"]
            if (len(files) != info[lang + "_file_count"] or
                    sum(len(f["decls"]) for f in files) != info[lang + "_decl_count"]):
                raise ValueError("Incomplete declaration inventory")
            for item in files:
                path = item["path"]
                if not path.startswith(prefix) or ".." in path.split("/") or "//" in path:
                    raise ValueError("Invalid inventory path")
                path = path[len(prefix):]
                if path.startswith(("tests/", "tools/", "Examples/")) or path in editorial:
                    continue
                names = sorted({n for n in item["decls"] if SIGNAL.search(n) and n not in editorial})
                if not names:
                    continue
                link = f"{BASE}/{repo}/blob/{mounted[repo]}/{quote(path)}"
                label = sr.literal(" ".join(path.split("/")[-1].split()))
                extra = f" (+{len(names)-1})" if len(names) > 1 else ""
                name = sr.literal(" ".join(names[0].split())[:125])
                yield route(repo, path), f"- [Declaration · {label}]({link}) · {name}{extra}"
    if seen != mounted.keys():
        raise ValueError("Incomplete repository list")


def candidates(entries, editorial, search, get_pins=pins, read=raw):
    hub, mounted = get_pins()
    for slug, (repo, path, digest) in SOURCES.items():
        rows = read_rows(read(repo, mounted[repo], path), digest)
        for line in missing(slug, rows, entries, mounted[repo]):
            yield slug, line
    inventory = json.loads(read(HUB, hub, "okf/generated/inventory.json"))
    yield from declarations(inventory, mounted, editorial)
    for (repo, number), item in sorted(search(QUERY, merged=True).items()):
        if repo not in ROUTES:
            continue
        url = f"{BASE}/{repo}/pull/{number}"
        if re.search(re.escape(url) + r"(?!\d)", editorial):
            continue
        title = " ".join(item["title"].split())
        if not (sr.FINDING.search(title) or re.search(
                r"\b(?:counterexamples?|refut(?:e[ds]?|ation)|false as stated|unsound)\b", title, re.I)):
            continue
        yield route(repo, title), f"- [Merged PR · {repo} #{number}]({url}) · {sr.literal(title[:155])}"
