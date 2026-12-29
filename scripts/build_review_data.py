"""Bundle data/books/*.json and data/entries/**/*.md into docs/review-data.json."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import check_data  # noqa: E402

WORK_ORDER = ["htt", "ha", "rv", "cisinski"]
OUTPUT = ROOT / "docs" / "review-data.json"


def ref_sort_key(ref: str) -> tuple:
    parts = re.split(r"(\d+)", ref)
    key = []
    for p in parts:
        if not p:
            continue
        if p.isdigit():
            key.append((0, int(p), ""))
        else:
            key.append((1, 0, p))
    return tuple(key)


def work_sort_key(work: str) -> tuple[int, str]:
    try:
        return (WORK_ORDER.index(work), work)
    except ValueError:
        return (len(WORK_ORDER), work)


def split_statement(body: str) -> tuple[str, str]:
    """Extract an initial '## Statement' or '## Source Excerpt' section body."""
    normalized = body.replace("\r\n", "\n").lstrip("\n")
    m = re.match(r"^##\s+(?:Statement|Source Excerpt)\s*\n", normalized)
    if not m:
        return "", normalized.strip()
    after = normalized[m.end() :]
    next_heading = re.search(r"^##\s+", after, flags=re.MULTILINE)
    if next_heading:
        return after[: next_heading.start()].strip(), after[next_heading.start() :].strip()
    return after.strip(), ""


def collect_tags(meta: dict) -> list[str]:
    tags: list[str] = []
    seen: set[str] = set()

    def add(value: object) -> None:
        if isinstance(value, list):
            for item in value:
                add(item)
            return
        if not isinstance(value, str):
            return
        tag = value.strip()
        if tag and tag not in seen:
            seen.add(tag)
            tags.append(tag)

    add(meta.get("category"))
    add(meta.get("severity"))
    add(meta.get("status"))
    review = meta.get("human_review")
    if isinstance(review, str) and review.strip():
        add(f"review-{review.strip()}" if review.strip() in {"pending", "disputed"} else review.strip())
    return tags


def build() -> dict:
    books, book_errors = check_data.load_books()
    _, entry_errors = check_data.check_entries(books)
    errors = book_errors + entry_errors
    if errors:
        raise SystemExit("\n".join(f"ERROR: {e}" for e in errors))

    entries = []
    for path in sorted(check_data.ENTRIES_DIR.rglob("*.md")):
        rel = path.relative_to(ROOT)
        meta, body = check_data.parse_frontmatter(path.read_text(encoding="utf-8"), rel)
        section = str(meta["section"])
        chapter = section.split(".", 1)[0]
        statement_md, rest_md = split_statement(body)
        entries.append(
            {
                "id": meta["id"],
                "work": meta["work"],
                "refs": meta["refs"],
                "chapter": chapter,
                "section": section,
                "kind": meta["kind"],
                "title": meta.get("title", ""),
                "edition": meta["edition"],
                "printed_pages": str(meta["printed_pages"]),
                "pdf_pages": str(meta.get("pdf_pages", "")),
                "source_url": meta["source_url"],
                "hub_issue": meta.get("hub_issue"),
                "category": meta.get("category", []) if isinstance(meta.get("category"), list) else ([meta["category"]] if meta.get("category") else []),
                "severity": meta.get("severity", ""),
                "status": meta.get("status", ""),
                "human_review": meta["human_review"],
                "reviewers": meta.get("reviewers", []),
                "lean_links": meta.get("lean_links", []),
                "tags": collect_tags(meta),
                "statement_md": statement_md,
                "rest_md": rest_md,
            }
        )

    entries.sort(key=lambda e: (work_sort_key(e["work"]), ref_sort_key(e["refs"][0])))
    ordered_books = {
        k: books[k]
        for k in sorted(books, key=work_sort_key)
    }
    return {"books": ordered_books, "entries": entries}


def main() -> int:
    payload = build()
    OUTPUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {OUTPUT.relative_to(ROOT)} ({len(payload['books'])} books, {len(payload['entries'])} entries).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
