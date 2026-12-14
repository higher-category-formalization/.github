"""Propose a reviewed update from a clean main checkout on GitHub Actions."""
import json
import subprocess
from hashlib import sha256

from findings import ORG, PAGE, collect, render

REPO = f"{ORG}/.github"
PREFIX = "automation/findings-"
REVIEWER = "kotonagusi"


def git(*args):
    return subprocess.check_output(["git", *args], text=True).strip()


def api(path, **payload):
    command = ["gh", "api", f"repos/{REPO}/{path}"]
    if payload:
        command.extend(["--method", "POST", "--input", "-"])
    return json.loads(subprocess.check_output(command, input=json.dumps(payload).encode() if payload else None))


def ensure_review(pr):
    number = pr["number"]
    print(f"Update PR https://github.com/{REPO}/pull/{number}")
    if any(user["login"] == REVIEWER for user in pr["requested_reviewers"]):
        return
    reviews = api(f"pulls/{number}/reviews?per_page=100")
    if any(r["user"] and r["user"]["login"] == REVIEWER for r in reviews):
        return
    api(f"pulls/{number}/requested_reviewers", reviewers=[REVIEWER])


def propose():
    # Retry a failed review request without changing the diff under review.
    for pr in api("pulls?state=open&base=main&per_page=100"):
        head = pr["head"]
        if head["repo"] and head["repo"]["full_name"] == REPO and head["ref"].startswith(PREFIX):
            ensure_review(pr)
            return

    current = PAGE.read_text(encoding="utf-8")
    updated = render(current, collect())
    if current == updated:
        print("No index changes.")
        return

    digest = sha256((current + "\0" + updated).encode()).hexdigest()[:20]
    branch = PREFIX + digest
    if api(f"pulls?state=closed&base=main&head={ORG}:{branch}"):
        print("This exact proposal was already closed.")
        return

    PAGE.write_text(updated, encoding="utf-8")
    git("add", "--", str(PAGE))
    git("diff", "--cached", "--check")
    if git("ls-remote", "--heads", "origin", f"refs/heads/{branch}"):
        # A previous run may have pushed before PR creation failed.
        git("fetch", "--depth=1", "origin", f"refs/heads/{branch}")
        if git("rev-parse", "FETCH_HEAD^{tree}") != git("write-tree"):
            raise RuntimeError("Remote proposal changed. Refusing to overwrite it.")
    else:
        git("switch", "-c", branch)
        git("-c", "user.name=github-actions[bot]",
            "-c", "user.email=41898282+github-actions[bot]@users.noreply.github.com",
            "commit", "-m", "Refresh the formalization findings index", "--", str(PAGE))
        git("push", "origin", f"HEAD:refs/heads/{branch}")

    pr = api("pulls", base="main", head=branch, title="Update the formalization findings index",
             body="Review the linked reports, classifications and proof references before merging. "
                  "This automated proposal updates only the issue index in `profile/FINDINGS.md`. "
                  "The issue titles are untrusted input. Closing an issue does not verify its claim.")
    ensure_review(pr)


if __name__ == "__main__":
    propose()
