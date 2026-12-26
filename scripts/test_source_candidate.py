import hashlib
import json
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import source_candidate as c


class SourceCandidateTest(unittest.TestCase):
    def setUp(self):
        self.hub_shared = "a" * 40
        self.book_shared = "b" * 40
        self.package = {"type": "git", "name": "«lean-formalizations»", "inputRev": "main",
                        "rev": self.book_shared, "url": c.ORG + c.SHARED}
        self.data = {
            "docs/ledger.csv": (b"ref,status\n1,proved\n2,refuted\n3,reused\n4,planned\n"),
            "lakefile.toml": b"example",
            "lean-toolchain": b"example\n",
            "lake-manifest.json": self.manifest([self.package]),
        }
        self.info = {
            "sha256": self.digests(), "toolchain": "example",
            "coverage": {"rows": 4, "complete": 2,
                         "counts": dict(proved=1, reused=1, refuted=1, planned=1)},
            "lake_revisions": {c.SHARED: self.book_shared},
            "lake_sources": {c.SHARED: {"url": self.package["url"], "subDir": None}},
            "uses_hub_shared_revision": False,
        }

    def manifest(self, packages):
        return json.dumps({"packagesDir": ".lake/packages", "packages": packages}).encode()

    def digests(self):
        return {k: hashlib.sha256(v).hexdigest() for k, v in self.data.items()}

    def test_shared_versions_and_coverage(self):
        pins, _ = c.validate_book(self.info, self.data, self.hub_shared)
        self.assertEqual(pins[c.SHARED], self.book_shared)
        for key, bad in (("uses_hub_shared_revision", True), ("coverage", {"complete": 3}),
                         ("lake_revisions", {c.SHARED: self.hub_shared}), ("lake_sources", {}),
                         ("toolchain", "other")):
            with self.subTest(key=key), self.assertRaises(ValueError):
                c.validate_book({**self.info, key: bad}, self.data, self.hub_shared)

    def test_modified_frozen_input(self):
        for name in c.INPUTS:
            with self.subTest(file=name), self.assertRaisesRegex(ValueError, "digest"):
                c.validate_book(self.info, {**self.data, name: b"changed"}, self.hub_shared)

    def test_duplicate_and_invalid_packages(self):
        for extra in ({"name": c.SHARED}, {"name": "../other"}, {"rev": "main"}):
            self.data["lake-manifest.json"] = self.manifest([self.package, {**self.package, **extra}])
            with self.subTest(extra=extra), self.assertRaises(ValueError):
                c.validate_book({**self.info, "sha256": self.digests()}, self.data, self.hub_shared)

    def test_repeated_ledger_reference(self):
        self.data["docs/ledger.csv"] += b"1,proved\n"
        with self.assertRaisesRegex(ValueError, "references"):
            c.validate_book({**self.info, "sha256": self.digests()}, self.data, self.hub_shared)

    def test_restore_never_reuses_a_directory(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(c, "git") as git:
            with self.assertRaises(FileExistsError):
                c.verify(json.loads(c.LOCK.read_bytes()), Path(tmp), fetch=True)
            for value in ("HEAD", "1234567", "0" * 40, "-u", None):
                with self.assertRaises(ValueError):
                    c.pin(value)
            with self.assertRaisesRegex(ValueError, "URL"):
                c.checkout(Path(tmp), "bad", "file:///repo", self.book_shared, True)
            git.assert_not_called()

    def test_tree_equivalence_is_distinct_from_a_build_verdict(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            subprocess.run(["git", "init", "-q", str(repo)], check=True)

            def commit():
                c.git(repo, "add", "input")
                c.git(repo, "-c", "user.name=Test", "-c", "user.email=test@example.org",
                      "-c", "commit.gpgsign=false", "commit", "-q", "--allow-empty", "-m", "fixture")
                return c.git(repo, "rev-parse", "HEAD").decode().strip()

            (repo / "input").write_text("first")
            evidence = {"tested_commit": commit(),
                        "tree": c.git(repo, "rev-parse", "HEAD^{tree}").decode().strip()}
            self.assertNotEqual(commit(), evidence["tested_commit"])
            c.compare_tested_tree(repo, evidence, False)
            (repo / "input").write_text("second")
            with self.assertRaisesRegex(ValueError, "Local changes"):
                c.checkout(repo.parent, repo.name, c.ORG + c.BOOK,
                           c.git(repo, "rev-parse", "HEAD").decode().strip(), False)
            commit()
            with self.assertRaisesRegex(ValueError, "tree differs"):
                c.compare_tested_tree(repo, evidence, False)
