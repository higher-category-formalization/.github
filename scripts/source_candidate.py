"""Restore and verify an HCF source candidate. Never build, tag or publish."""

import argparse
import csv
import hashlib
import io
import json
import re
import subprocess
from collections import Counter
from pathlib import Path

LOCK = Path(__file__).resolve().parents[1] / "profile/reliability/candidate/sources.json"
ORG = "https://github.com/higher-category-formalization/"
HUB = "synthetic-and-analytic-higher-categories"
BOOK = "higher-topos-theory"
SHARED = "lean-formalizations"
INPUTS = ("docs/ledger.csv", "lean-toolchain", "lakefile.toml", "lake-manifest.json")


def require(ok, message):
    if not ok:
        raise ValueError(message)


def pin(value):
    require(isinstance(value, str) and re.fullmatch("[0-9a-f]{40}", value)
            and value != "0" * 40, f"Expected a full commit ID, got {value!r}")
    return value


def git(repo, *args):
    return subprocess.check_output(
        ["git", "--no-replace-objects", "-C", str(repo), *args]
    )


def blob(repo, filename):
    return git(repo, "cat-file", "blob", "HEAD:" + filename)


def checkout(root, path, url, sha, fetch):
    pin(sha)
    github = r"https://github[.]com/[a-zA-Z0-9][\w.-]*/[a-zA-Z0-9][\w.-]*"
    require(url == ORG + ".github" or re.fullmatch(github, url),
            f"Unexpected repository URL for {path}")
    repo = root / path
    require(repo.resolve() == repo, f"Unexpected link or path component in {path}")
    if fetch:
        repo.mkdir(parents=True, exist_ok=True)
        require(not any(repo.iterdir()), f"Nonempty destination at {path}")
        git(repo, "init", "-q")
        git(repo, "remote", "add", "origin", url)
        git(repo, "fetch", "-q", "--no-tags", "--no-recurse-submodules", "--depth=1",
            "origin", sha)
        git(repo, "checkout", "-q", "--detach", sha)
    require((repo / ".git").is_dir(), f"Missing source checkout at {path}")
    require(git(repo, "rev-parse", "HEAD").decode().strip() == sha, f"Wrong pin at {path}")
    require(not git(repo, "status", "--porcelain", "--ignore-submodules=all",
                    "--untracked-files=normal"), f"Local changes at {path}")
    print(f"Verified {path} at {sha[:12]}", flush=True)
    return repo


def validate_book(info, data, shared):
    digests = {name: hashlib.sha256(data[name]).hexdigest() for name in INPUTS}
    require(digests == info["sha256"], "Book input digest mismatch")
    require(data["lean-toolchain"].decode().strip() == info["toolchain"], "Toolchain mismatch")
    rows = list(csv.DictReader(io.StringIO(data["docs/ledger.csv"].decode())))
    refs = {row["ref"] for row in rows}
    counts = Counter(row["status"] for row in rows)
    require(rows and "" not in refs and len(rows) == len(refs), "Invalid Book references")
    require(counts.keys() <= {"proved", "reused", "refuted", "planned", "blocked"},
            "Unknown ledger status")
    require(info["coverage"] == {"complete": counts["proved"] + counts["reused"],
                                 "counts": dict(counts), "rows": len(rows)}, "Coverage mismatch")
    manifest = json.loads(data["lake-manifest.json"])
    require(manifest["packagesDir"] == ".lake/packages", "Unexpected Lake package directory")
    revisions, sources = {}, {}
    for row in manifest["packages"]:
        name = row["name"]
        if name.startswith("«") and name.endswith("»"):
            name = name[1:-1]
        require(re.fullmatch(r"[A-Za-z0-9][\w.-]*", name) and name not in revisions
                and row["type"] == "git", f"Unsupported or duplicate Lake package {name!r}")
        revisions[name] = pin(row["rev"])
        sources[name] = {"url": row["url"], "subDir": row.get("subDir")}
    require(sources == info["lake_sources"] and revisions == info["lake_revisions"],
            "Lake sources or revisions differ from the pinned manifest")
    require(info["uses_hub_shared_revision"] is (revisions[SHARED] == shared),
            "Shared library comparison mismatch")
    return revisions, sources


def compare_tested_tree(book, evidence, fetch):
    """Check the scope of a cited report, without interpreting its verdict."""
    tested, tree = pin(evidence["tested_commit"]), pin(evidence["tree"])
    if fetch:
        git(book, "fetch", "-q", "--no-tags", "--no-recurse-submodules",
            "--depth=1", "origin", tested)
    require(git(book, "cat-file", "-t", tested).strip() == b"commit",
            "Reported Book revision must identify a commit")
    for commit in ("HEAD", tested):
        actual = git(book, "rev-parse", "--verify", commit + "^{tree}").decode().strip()
        require(actual == tree, f"Reported Book tree differs at {commit}")
    return tree


def verify(candidate, root, fetch=False):
    snapshot = candidate["snapshot"]
    require(candidate["format"] == 1 and snapshot["schema"] == 1, "Unsupported record")
    hub_pin, profile_pin = pin(snapshot["hub"]), pin(candidate["profile"])
    root = root.resolve()
    if fetch:
        root.mkdir(parents=True, exist_ok=False)
    hub = checkout(root, "hub", ORG + HUB, hub_pin, fetch)
    profile = checkout(root, "profile", ORG + ".github", profile_pin, fetch)
    for name, file in (("citation", "CITATION.cff"), ("references", "REFERENCES.bib")):
        require(snapshot[name] == f"{ORG}{HUB}/blob/{hub_pin}/{file}" and blob(hub, file),
                f"Invalid citation link for {file}")
    for file in ("profile/FINDINGS.md", "profile/FINDINGS-ISSUES.md", "profile/audit/sample.csv"):
        require(blob(profile, file), f"Missing {file}")
    mounts = {}
    for line in git(hub, "ls-tree", "HEAD:external").decode().splitlines():
        mode, kind, sha, name = line.split(maxsplit=3)
        if (mode, kind) == ("160000", "commit"):
            require(re.fullmatch(r"[A-Za-z0-9][\w.-]*", name), "Invalid mount name")
            url = git(hub, "config", "--blob", "HEAD:.gitmodules",
                      "--get", f"submodule.external/{name}.url").decode().strip()
            require(url.removesuffix(".git") == ORG + name, f"Unexpected origin for {name}")
            mounts[name] = {"sha": sha, "url": ORG + name + "/tree/" + sha}
    require(mounts == snapshot["mounts"], "Hub submodules do not match the recorded pins")
    for name, source in mounts.items():
        checkout(root, "hub/external/" + name, ORG + name, source["sha"], fetch)
    book = hub / "external" / BOOK
    info = snapshot["book"]
    require(info["ledger"] == ORG + BOOK + "/blob/" + mounts[BOOK]["sha"] + "/docs/ledger.csv",
            "Wrong Book ledger link")
    if "book_evidence" in candidate:
        tree = compare_tested_tree(book, candidate["book_evidence"], fetch)
        print(f"Both Book commits have tree {tree}. Read the report separately.")
    data = {name: blob(book, name) for name in INPUTS}
    revisions, sources = validate_book(info, data, mounts[SHARED]["sha"])
    for name, sha in sorted(revisions.items()):
        checkout(root, f"hub/external/{BOOK}/.lake/packages/{name}",
                 sources[name]["url"], sha, fetch)
    print(f"Source check passed for Hub, profile, {len(mounts)} mounts and "
          f"{len(revisions)} Lake packages. Build and review are separate.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path, help="Candidate directory")
    parser.add_argument("--record", type=Path, default=LOCK)
    parser.add_argument("--fetch", action="store_true",
                        help="Restore sources into a new directory before verifying")
    args = parser.parse_args()
    try:
        verify(json.loads(args.record.read_bytes()), args.root, args.fetch)
    except (OSError, ValueError, KeyError, TypeError, subprocess.CalledProcessError) as exc:
        parser.exit(1, f"Source check failed: {exc}\n")


if __name__ == "__main__":
    main()
