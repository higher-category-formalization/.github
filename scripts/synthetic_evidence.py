"""Report exact-pin Rzk CI, source scope and separately recorded Lean replay."""
import hashlib
import json
from pathlib import Path
import re
import subprocess

import report_sources as src

SHOTT, FORMAL, CORE = "rzk-shott", "rzk-formalizations", "rzk-lean-core"
# Approved shapes of the two typecheck workflows and rzk.yaml manifests. Changing
# compiler flags, checkout, include patterns or the action needs a fresh reading.
PROFILES = {
    SHOTT: ("rzk.yml", "Check formalisations", "Typecheck all files in rzk.yaml",
            "c1d43a46ca4fa43f6d2672a47fd3ba9da06b0acd2ffb5dbf59a56b58814e47d4",
            "0352ac08348805e51f05bdc176869acdff6f6840b07b7c48fc32034542d86c5a"),
    FORMAL: ("typecheck.yml", "typecheck", "Run rzk-lang/rzk-action@v1",
             "6fce7e482d7ee6cde1a889c7dfed0ab4306e332edde67c2e01af04d8025757d8",
             "a8449ba0b1f89904752a04e77b8f313d0077e4a3e48ba5299a3dacb838e5a651"),
}
DEPENDENCY = "aa07146b1b032dc055085c97cd2984236550e731970b7a81aaa034a4defe476c"
STAGES = ("RSTT diagnostic", "Lean replay", "Model and assumptions", "End to end")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def tree(data):
    if data["truncated"] or not data["tree"]:
        raise ValueError("Missing Git tree entries")
    return {f["path"]: f["sha"] for f in data["tree"] if f["type"] in ("blob", "commit")}


def modules(files, roots):
    return {p for p in files if p.startswith(roots) and p.endswith(".rzk.md")}


def corpus(repo, pin, files):
    if "rzk.yaml" not in files or digest(src.raw(repo, pin, "rzk.yaml")) != PROFILES[repo][4]:
        return None, None
    shared = ("src/hott/", "src/simplicial-hott/")
    if repo == SHOTT:
        return sorted(modules(files, shared + ("src/triangulated/",))), None
    if ".gitmodules" not in files or digest(src.raw(repo, pin, ".gitmodules")) != DEPENDENCY:
        return None, None
    dependency = src.revision(files["dependencies/sHoTT"])
    endpoint = f"repos/rzk-lang/sHoTT/git/trees/{dependency}?recursive=1"
    dep = tree(json.loads(subprocess.check_output(["gh", "api", endpoint], timeout=60)))
    own, extra = modules(files, "src/"), modules(dep, shared)
    if not extra or not own:
        raise ValueError("Incomplete project manifest")
    return sorted(own | {"dependencies/sHoTT/" + p for p in extra}), dependency


def check(repo, pin, workflow, api=src.api):
    """Accept a job only on the latest matching push at this revision and attempt."""
    path, job, step, expected, _ = PROFILES[repo]
    path = ".github/workflows/" + path
    versions = re.findall(rb"rzk-version:\s*(v[0-9]+\.[0-9]+\.[0-9]+)\s*$", workflow, re.M)
    if len(versions) != 1 or digest(workflow.replace(versions[0], b"v0.11.4")) != expected:
        return "Unknown", None, None
    version = versions[0].decode()
    response = api(repo, f"actions/runs?head_sha={pin}&per_page=100")
    if response["total_count"] != len(response["workflow_runs"]):
        raise ValueError("Incomplete run history")
    runs = [r for r in response["workflow_runs"]
            if r["path"] == path and r["event"] == "push" and r["head_sha"] == pin
            and r["head_branch"] == "main" and r["head_repository"]["full_name"] == f"{src.ORG}/{repo}"]
    if not runs:
        return "Unknown", version, None
    run = max(runs, key=lambda r: r["id"])
    attempt = run["run_attempt"]
    url = f"{src.BASE}/{repo}/actions/runs/{run['id']}/attempts/{attempt}"
    if run["status"] != "completed":
        return "Pending", version, url
    data = api(repo, f"actions/runs/{run['id']}/attempts/{attempt}/jobs?per_page=100")
    if data["total_count"] != len(data["jobs"]):
        raise ValueError("Incomplete typecheck jobs")
    matches = [j for j in data["jobs"] if j["name"] == job and j["head_sha"] == pin
               and j["run_id"] == run["id"] and j["run_attempt"] == attempt]
    if len(matches) != 1:
        return "Unknown", version, url
    target, = matches
    url = f"{src.BASE}/{repo}/actions/runs/{run['id']}/job/{target['id']}"
    results = [s["conclusion"] for s in target["steps"] if s["name"] == step]
    if results == ["failure"]:
        return "Failed", version, url
    if results == ["success"] and target["conclusion"] == run["conclusion"] == "success":
        return "Passed", version, url
    return "Unknown", version, url


def stages(progress, pin, core):
    """A successful project build cannot fill any of these cells."""
    section = progress.partition("## Rzk verification evidence\n")[2].split("\n## ", 1)[0]
    source = f"{src.BASE}/{SHOTT}/blob/{pin}/"
    tied = any(source in line and "S-is-rezk-II" in line for line in section.splitlines())
    results = dict.fromkeys(STAGES, "Unknown")
    for label in STAGES:
        cells = [line.split("|")[2] for line in section.splitlines() if line.startswith(f"| {label} |")]
        if not tied or len(cells) != 1:
            continue
        evidence = cells[0]
        if not re.search(r"\]\(https://github\.com/higher-category-formalization/", evidence):
            continue
        if label != "RSTT diagnostic" and core not in evidence:
            continue
        if label == "RSTT diagnostic" and pin not in evidence:
            continue
        status = re.match(r"\s*\*\*(Passed|Failed)\*\*", evidence)
        if status:
            results[label] = status[1] + " (Hub record)"
    return results


def changed_paths(old, current, suffix):
    return sorted(p for p in old.keys() | current.keys()
                  if p.endswith(suffix) and old.get(p) != current.get(p))


def render():
    hub = src.head()
    progress = src.raw(src.HUB, hub, "okf/generated/progress.md").decode()
    evidence = f"{src.BASE}/{src.HUB}/blob/main/okf/generated/progress.md#rzk-verification-evidence"
    lines = ["# Rzk and proof transfer", "",
             f"[Hub evidence]({evidence}) · [Checks and module lists]({src.PROFILE}/actions/workflows/synthetic-evidence.yml)",
             "", "## Upstream Rzk checks", "",
             "These are existing CI jobs for the exact source revisions selected by the Hub. "
             "Module counts come from the pinned manifests. They include dependencies where specified. "
             "They do not measure theorem coverage.", "",
             "| Source revision | Configured checker | Manifest files | Typecheck | Changed source files |",
             "| --- | --- | ---: | --- | ---: |"]
    records = {"hub": hub, "sources": {}}
    for repo in (SHOTT, FORMAL, CORE):
        current, prior = src.mounts(hub, repo)
        new, old = [tree(src.api(repo, f"git/trees/{sha}?recursive=1")) for sha in (current, prior)]
        changes = changed_paths(old, new, ".lean" if repo == CORE else ".rzk.md")
        link = f"{src.BASE}/{repo}"
        delta = f"[{len(changes)}]({link}/compare/{prior}...{current})"
        record = dict(pin=current, previous=prior, changed=changes)
        records["sources"][repo] = record
        if repo == CORE:
            break
        paths, dependency = corpus(repo, current, new)
        workflow = ".github/workflows/" + PROFILES[repo][0]
        result, version, url = check(repo, current, src.raw(repo, current, workflow) if workflow in new else b"")
        if not paths:
            result = "Unknown"
        record.update(manifest=paths, dependency=dependency, checker=version, typecheck=result, evidence=url)
        status = f"[{result}]({url})" if url else result
        lines.append(f"| [{repo} · {current[:7]}]({link}/tree/{current}) | {version or 'Unknown'} "
                     f"| {len(paths) if paths else 'Unknown'} | {status} | {delta} |")
    formal = records["sources"][FORMAL]
    if formal["dependency"]:
        dep = formal["dependency"]
        external = sum(p.startswith("dependencies/") for p in formal["manifest"])
        lines += ["", f"Formalizations includes {len(formal['manifest'])-external} local files and {external} files "
                  f"from [upstream sHoTT {dep[:7]}](https://github.com/rzk-lang/sHoTT/tree/{dep}). "
                  "The organization fork above has its own revision."]
    current, prior = records["sources"][CORE]["pin"], records["sources"][CORE]["previous"]
    lines += ["", "## Lean core and bridge", "",
              f"[Core {current[:7]}]({link}/tree/{current}) · {delta} Lean files changed since "
              f"[{prior[:7]}]({link}/tree/{prior}). File counts describe activity only.", "",
              "| Component | Lean files | Changed, including removals |", "| --- | ---: | ---: |"]
    for part in ("RzkCore", "RzkSource", "Bridge", "Semantics", "tests"):
        count = sum(p.startswith(part + "/") and p.endswith(".lean") for p in new)
        edited = sum(p.startswith(part + "/") for p in changes)
        lines.append(f"| [{part}]({link}/tree/{current}/{part}) | {count} | {edited} |")
    records["stages"] = stages(progress, records["sources"][SHOTT]["pin"], current)
    lines += ["", "## Rezk completeness of S", "",
              f"Each stage concerns \x60S-is-rezk-II\x60. [Read the exact evidence and assumptions]({evidence}). "
              "Unknown means a matching record is missing or its scope needs checking. "
              "The upstream typecheck alone cannot establish replay or model validity.", "",
              "| Stage | Recorded result |", "| --- | --- |"]
    lines.extend(f"| {key} | {value} |" for key, value in records["stages"].items())
    return "\n".join(lines) + "\n", records


if __name__ == "__main__":
    report, records = render()
    Path("report.md").write_text(report, encoding="utf-8")
    Path("evidence.json").write_text(json.dumps(records, indent=2) + "\n", encoding="utf-8")
