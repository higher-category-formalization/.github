"""Offline structural validator for human-review data under data/."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
BOOKS_DIR = DATA / "books"
ENTRIES_DIR = DATA / "entries"

REQUIRED_FIELDS = {
    "id",
    "work",
    "refs",
    "section",
    "kind",
    "edition",
    "printed_pages",
    "source_url",
    "human_review",
}
ALLOWED_KINDS = {
    "Definition",
    "Proposition",
    "Lemma",
    "Corollary",
    "Theorem",
    "Remark",
    "Example",
    "Notation",
    "Prose",
}
ALLOWED_SEVERITY = {"statement", "proof", "notation"}
ALLOWED_STATUS = {"open", "fixed-in-formalization", "disputed", "resolved"}
ALLOWED_HUMAN_REVIEW = {"pending", "supported", "partial", "disputed", "inconclusive"}
HEX40 = re.compile(r"^[0-9a-f]{40}$")
REQUIRED_LEAN_LINK_KEYS = {"label", "repo", "commit", "path"}


def parse_scalar(raw: str):
    value = raw.strip()
    if value == "":
        return ""
    if value.startswith('"') and value.endswith('"'):
        return json.loads(value)
    if value.startswith("'") and value.endswith("'"):
        return value[1:-1].replace("''", "'")
    if value.startswith("[") and value.endswith("]"):
        return json.loads(value)
    if re.fullmatch(r"\d+", value):
        return int(value)
    return value


def parse_frontmatter(text: str, path: Path) -> tuple[dict, str]:
    normalized = text.replace("\r\n", "\n")
    if not normalized.startswith("---\n"):
        raise ValueError(f"{path}: missing opening YAML frontmatter delimiter '---'")
    end = normalized.find("\n---\n", 4)
    if end == -1:
        raise ValueError(f"{path}: missing closing YAML frontmatter delimiter '---'")
    block = normalized[4:end]
    body = normalized[end + 5 :]

    meta: dict = {}
    lines = block.split("\n")
    i = 0
    while i < len(lines):
        line = lines[i]
        if not line.strip() or line.lstrip().startswith("#"):
            i += 1
            continue
        if ":" not in line or line.startswith((" ", "\t", "-")):
            raise ValueError(f"{path}: unsupported YAML line: {line!r}")
        key, rest = line.split(":", 1)
        key = key.strip()
        rest = rest.strip()
        if rest != "":
            meta[key] = parse_scalar(rest)
            i += 1
            continue
        # Parse a simple list of mapping items (e.g., lean_links).
        items = []
        i += 1
        while i < len(lines):
            sub = lines[i]
            if not sub.strip() or sub.lstrip().startswith("#"):
                i += 1
                continue
            if not sub.startswith((" ", "\t")):
                break
            stripped = sub.strip()
            if stripped.startswith("- "):
                entry_text = stripped[2:].strip()
                if ":" in entry_text:
                    k, v = entry_text.split(":", 1)
                    items.append({k.strip(): parse_scalar(v)})
                else:
                    items.append(parse_scalar(entry_text))
            elif items and isinstance(items[-1], dict) and ":" in stripped:
                k, v = stripped.split(":", 1)
                items[-1][k.strip()] = parse_scalar(v)
            else:
                raise ValueError(f"{path}: unsupported nested YAML line: {sub!r}")
            i += 1
        meta[key] = items
    return meta, body


def load_books() -> tuple[dict[str, dict], list[str]]:
    errors: list[str] = []
    books: dict[str, dict] = {}
    if not BOOKS_DIR.is_dir():
        return books, [f"Missing directory: {BOOKS_DIR}"]
    for path in sorted(BOOKS_DIR.glob("*.json")):
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"{path.relative_to(ROOT)}: invalid JSON ({exc})")
            continue
        for key in ("work", "title", "short_title", "edition", "source_url", "titles"):
            if key not in data or not data[key]:
                errors.append(f"{path.relative_to(ROOT)}: missing required key '{key}'")
        if data.get("work") != path.stem:
            errors.append(f"{path.relative_to(ROOT)}: work '{data.get('work')}' does not match filename")
        books[path.stem] = data
    return books, errors


def check_entries(books: dict[str, dict]) -> tuple[int, list[str]]:
    errors: list[str] = []
    seen_ids: set[str] = set()
    count = 0
    if not ENTRIES_DIR.is_dir():
        return 0, [f"Missing directory: {ENTRIES_DIR}"]
    for path in sorted(ENTRIES_DIR.rglob("*.md")):
        rel = path.relative_to(ROOT)
        count += 1
        try:
            meta, body = parse_frontmatter(path.read_text(encoding="utf-8"), rel)
        except Exception as exc:
            errors.append(str(exc))
            continue

        missing = sorted(REQUIRED_FIELDS - set(meta))
        if missing:
            errors.append(f"{rel}: missing required frontmatter fields: {', '.join(missing)}")
            continue

        entry_id = meta["id"]
        if not isinstance(entry_id, str) or not entry_id:
            errors.append(f"{rel}: 'id' must be a non-empty string")
        elif entry_id in seen_ids:
            errors.append(f"{rel}: duplicate id '{entry_id}'")
        else:
            seen_ids.add(entry_id)

        work = meta["work"]
        expected_work = path.parent.name
        if work not in books:
            errors.append(f"{rel}: unknown work '{work}'")
        elif work != expected_work:
            errors.append(f"{rel}: work '{work}' does not match parent directory '{expected_work}'")
        else:
            titles = books[work].get("titles", {})
            section = str(meta["section"])
            if section not in titles:
                errors.append(f"{rel}: section '{section}' not found in data/books/{work}.json")

        refs = meta["refs"]
        if not isinstance(refs, list) or not refs or not all(isinstance(r, str) and r for r in refs):
            errors.append(f"{rel}: 'refs' must be a non-empty list of strings")

        if meta["kind"] not in ALLOWED_KINDS:
            errors.append(f"{rel}: invalid kind '{meta['kind']}'")
        if meta["human_review"] not in ALLOWED_HUMAN_REVIEW:
            errors.append(f"{rel}: invalid human_review '{meta['human_review']}'")
        if "severity" in meta and meta["severity"] not in ALLOWED_SEVERITY:
            errors.append(f"{rel}: invalid severity '{meta['severity']}'")
        if "status" in meta and meta["status"] not in ALLOWED_STATUS:
            errors.append(f"{rel}: invalid status '{meta['status']}'")
        if "hub_issue" in meta and not isinstance(meta["hub_issue"], int):
            errors.append(f"{rel}: 'hub_issue' must be an integer")
        if "source_url" in meta and not str(meta["source_url"]).startswith("https://"):
            errors.append(f"{rel}: 'source_url' must start with https://")

        lean_links = meta.get("lean_links")
        if lean_links is not None:
            if not isinstance(lean_links, list):
                errors.append(f"{rel}: 'lean_links' must be a list")
            else:
                for idx, item in enumerate(lean_links):
                    if not isinstance(item, dict):
                        errors.append(f"{rel}: lean_links[{idx}] must be a mapping")
                        continue
                    miss = sorted(REQUIRED_LEAN_LINK_KEYS - set(item))
                    if miss:
                        errors.append(f"{rel}: lean_links[{idx}] missing keys: {', '.join(miss)}")
                    elif not HEX40.match(str(item["commit"])):
                        errors.append(f"{rel}: lean_links[{idx}] commit must be a 40-char lowercase SHA")

        if not body.strip():
            errors.append(f"{rel}: body must not be empty")

    return count, errors


def main() -> int:
    books, book_errors = load_books()
    entry_count, entry_errors = check_entries(books)
    errors = book_errors + entry_errors
    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1
    print(f"OK: {len(books)} book catalog(s), {entry_count} entry file(s) validated.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
