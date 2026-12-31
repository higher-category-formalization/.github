"""Check inline file links in public documentation against the PR checkout."""
from pathlib import Path
import re
import unittest
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[2]
REPO = "https://github.com/higher-category-formalization/.github/"
LOCAL_URLS = (REPO + "blob/main/", REPO + "raw/refs/heads/main/")


def local_file(document, href):
    """Resolve relative links and this repo's main links. Keep pinned links external."""
    for prefix in LOCAL_URLS:
        if href.startswith(prefix):
            return ROOT / unquote(urlsplit(href[len(prefix):]).path)
    url = urlsplit(href)
    if url.scheme or url.netloc or not url.path:
        return None
    return document.parent / unquote(url.path)


def links(text):
    fence = None
    for number, line in enumerate(text.splitlines(), 1):
        marker = re.match(r"^ {0,3}(`{3,}|~{3,})", line)
        if marker:
            if fence is None:
                fence = marker[1]
            elif marker[1].startswith(fence):
                fence = None
        elif fence is None and not line.startswith("    "):
            for match in re.finditer(r"\]\(([^\s)]+)\)", line):
                yield number, match[1]


class ProfileDocs(unittest.TestCase):
    def test_link_forms(self):
        page = ROOT / "profile/README.md"
        self.assertEqual(local_file(page, "REVIEW.md#credit"), page.parent / "REVIEW.md")
        self.assertEqual(local_file(page, REPO + "blob/main/docs/a%20b.md?plain=1#L3"),
                         ROOT / "docs/a b.md")
        self.assertEqual(local_file(page, REPO + "raw/refs/heads/main/docs/table.zip"),
                         ROOT / "docs/table.zip")
        for link in ("#title", REPO + "blob/abc123/old.md", "https://example.org/x"):
            self.assertIsNone(local_file(page, link))
        self.assertEqual(list(links("~~~sh\n[x](skip)\n~~~\n[x](README.md)")), [(4, "README.md")])

    def test_public_documents(self):
        docs = [ROOT / "profile" / name for name in ("README.md", "RELATIONS.md", "REVIEW.md", "REVIEW-HA.md")]
        docs.extend((ROOT / "profile/reliability").rglob("*.md"))
        docs.extend((ROOT / "scripts").glob("*.md"))
        if (ROOT / "docs/README.md").exists():
            docs.append(ROOT / "docs/README.md")
        for doc in sorted(docs):
            self.assertTrue(doc.resolve().is_relative_to(ROOT))
            for line, href in links(doc.read_text(encoding="utf-8")):
                dest = local_file(doc, href)
                if dest is None:
                    continue
                with self.subTest(document=str(doc.relative_to(ROOT)), line=line, link=href):
                    self.assertTrue(dest.resolve().is_relative_to(ROOT), "Path leaves repository")
                    self.assertTrue(dest.exists(), "Missing file or directory")


if __name__ == "__main__":
    unittest.main()
