"""Read data at immutable public revisions. No checkouts of child repositories."""
import json
import re
import subprocess

ORG = "higher-category-formalization"
HUB = "synthetic-and-analytic-higher-categories"
BASE = f"https://github.com/{ORG}"
PROFILE = BASE + "/.github"


def revision(value):
    if not re.fullmatch("[a-f0-9]{40}", value):
        raise ValueError("Expected a full revision")
    return value


def api(repo, endpoint):
    return json.loads(subprocess.check_output(["gh", "api", f"repos/{ORG}/{repo}/{endpoint}"], timeout=60))


def raw(repo, sha, path, owner=ORG):
    url = f"https://raw.githubusercontent.com/{owner}/{repo}/{revision(sha)}/{path}"
    return subprocess.check_output(["curl", "-fsS", "--retry", "2", "--max-time", "45", url], timeout=150)


def head():
    return revision(api(HUB, "git/ref/heads/main")["object"]["sha"])


def mount(hub, repo):
    item = api(HUB, f"contents/external/{repo}?ref={revision(hub)}")
    if item["type"] != "submodule" or item["path"] != "external/" + repo:
        raise ValueError(f"Unexpected Hub mount for {repo}")
    return revision(item["sha"])


def mounts(hub, repo):
    """Use one fixed Hub snapshot even if main advances between calls."""
    history = api(HUB, f"commits?sha={revision(hub)}&path=external/{repo}&per_page=2")
    if len(history) != 2:
        raise ValueError("Two mounts required")
    current = mount(hub, repo)
    if current != mount(history[0]["sha"], repo):
        raise ValueError("Hub history and tree disagree")
    return current, mount(history[1]["sha"], repo)
