"""Read-only editorial report. Run with a full profile history, GitHub CLI and pdfLaTeX."""
import json
from pathlib import Path
import re
import subprocess
import tempfile

import htt_refutations as h
import pr_wording
from findings import HUB

ROOT = h.ROOT
HUB_URL = h.BASE + HUB
GUIDES = ("htt", "cisinski", "riehl-verity", "synthetic-category-theory", "papers",
          "lean-htt", "lean-shared", "rzk-mrsk", "lean-rzk-bridge")
ISSUE = re.compile(r"^\| \[[^]]+\]\(" + re.escape(HUB_URL) + r"/issues/(\d+)\)", re.M)
BOOK_URL = h.BASE + "higher-topos-theory"
PIN = "external/higher-topos-theory"


def github(path):
    return json.loads(subprocess.check_output(["gh", "api", f"repos/{h.ORG}/{HUB}/{path}"]))


def book_pair(get=github):
    commits = get(f"commits?path={PIN}&sha=main&per_page=2")
    if not isinstance(commits, list) or len(commits) != 2:
        raise ValueError("Need two Hub mounts")
    pins = []
    for item in commits:
        if not re.fullmatch("[0-9a-f]{40}", item["sha"]):
            raise ValueError("Invalid Hub revision")
        data = get(f"contents/{PIN}?ref={item['sha']}")
        if data["type"] != "submodule" or not re.fullmatch("[0-9a-f]{40}", data["sha"]):
            raise ValueError("Invalid HTT revision")
        pins.append(data["sha"])
    return pins


def pdf_ids(tex):
    entries = [line for line in tex.splitlines() if line.startswith(r"\entry{")]
    if not entries or any(not re.search(r"\\#\d+", line) for line in entries):
        raise ValueError("Check the TeX entry format")
    return {int(n) for line in entries for n in re.findall(r"\\#(\d+)", line)}


def normalize(data):
    # Different TeX hyphenation patterns can split the same word differently.
    return re.sub(rb"(?<=[A-Za-z])-[ \t]*\n[ \t]*(?=[a-z])", b"", data).split()


def rebuild(out):
    directory = ROOT / "profile/finding"
    for _ in range(2):
        subprocess.run(["pdflatex", "-no-shell-escape", "-halt-on-error", "-interaction=batchmode",
                        f"-output-directory={out}", "findings.tex"], cwd=directory, check=True, timeout=90)

    def text(path):
        data = subprocess.check_output(["pdftotext", "-layout", str(path), "-"], timeout=60)
        if not data.strip():
            raise ValueError("Could not compare the PDF text")
        return normalize(data)

    return text(directory / "findings.pdf") == text(out / "findings.pdf")


def flags(current, comparison):
    """Locate changes to inspect. A declaration can be a witness or part of a proof."""
    result = {}
    for ref, row in current.rows.items():
        if row["status"] != "refuted":
            continue
        signals = []
        if ref in comparison["recheck"]:
            signals.extend(comparison["recheck"][ref]["changed"])
        reports = [current.reports[u] for u in current.by_ref.get(ref, ())]
        if row["lean_declarations"] and any(re.search(
                r"\b(paper counterexample|not (?:yet )?formalized|no Lean proof|not a new Lean proof)\b",
                r["report"], re.I) for r in reports):
            signals.append("compare informal wording with listed Lean declarations")
        note = row["notes"]
        if re.search(r"corrected|repair|revised|spectrality", note, re.I) and ref in comparison["recheck"]:
            signals.append("check repair scope")
        if re.search(r"retract(?:ed|ion)|withdrawn|superseded", note, re.I):
            signals.append("check possible revision")
        if signals:
            result[ref] = signals
    return result


def report(current, comparison, tex, guides, same_pdf):
    result = h.build(current)
    counts = result["counts"]
    lines = ["# Findings checks", "",
             f"[Book {current.book[:7]}]({BOOK_URL}/blob/{current.book}/{h.LEDGER}) · "
             f"[HTT guide {current.profile[:7]}]({h.BASE}.github/blob/{current.profile}/{h.GUIDE}) · "
             f"Compared with Book {comparison['book'][:7]} and guide {comparison['profile'][:7]}.", "",
             f"**{counts['matched']} / {counts['refuted']}** refuted entries have a numbered passage match "
             f"across {counts['reports']} distinct reports. A match is a reading aid. "
             "Check each disputed clause and the scope of each declaration separately.", "",
             "## Unmatched references", ""]
    lines.extend(f"- [{ref}]({result['items'][ref]['ledger']})" for ref in result["unmatched"])
    if not result["unmatched"]:
        lines.append("None.")
    lines.extend(["", "## Changes and evidence to check", ""])
    signals = flags(current, comparison)
    for ref, reasons in signals.items():
        item = result["items"][ref]
        links = " ".join(f"[#{u.rsplit('/', 1)[1]}]({u})" for u in item["reports"])
        lines.append(f"- [{ref}]({item['ledger']}) · {', '.join(reasons)} {links}")
    for ref, change in comparison["recheck"].items():
        if change["after"] != "refuted":
            lines.append(f"- {ref} left the refuted set. Check the change to {change['after']}.")
    lines += ["", "## Shared reports", ""]
    for u in result["shared_reports"]:
        lines.append(f"- [#{u.rsplit('/', 1)[1]}]({u}) · " + ", ".join(result["reports"][u]["refuted_refs"]))
    ids = pdf_ids(tex)
    guides_only = {}
    covered = set()
    for name, guide in guides.items():
        found = {int(n) for n in ISSUE.findall(guide)}
        covered.update(found)
        if found - ids:
            guides_only[name] = sorted(found - ids)
    if not covered:
        raise ValueError("No Hub issues in reading guides")
    lines += ["", "## PDF and guide scope", "",
              "Rebuilt PDF text matches the committed PDF." if same_pdf else
              "**PDF text differs.** Review the rebuilt PDF in the run artifacts before publication.",
              "The mathematical notes are selective. These lists compare Hub issue numbers only. "
              "A difference may be intentional. Equal extracted text does not check the diagrams.", ""]
    for title, numbers in [*guides_only.items(), ("TeX only", sorted(ids - covered))]:
        if numbers:
            lines.append(f"- {title} ({len(numbers)}) · " +
                         " ".join(f"[#{n}]({HUB_URL}/issues/{n})" for n in numbers))
    result.update(comparison=comparison, flags=signals, pdf_text_matches=same_pdf,
                  guides_only=guides_only, tex_only=sorted(ids - covered))
    return "\n".join(lines) + "\n", result


def main():
    head = h.commit(ROOT, "HEAD")
    history = h.git(ROOT, "rev-list", "-2", head, "--", h.GUIDE).splitlines()
    if len(history) != 2:
        raise ValueError("Full guide history required")
    book, previous = book_pair()
    with tempfile.TemporaryDirectory() as repo:
        subprocess.run(["git", "init", "-q", "--bare", repo], check=True)
        subprocess.run(["git", "-C", repo, "fetch", "--depth=1", "--no-tags", BOOK_URL + ".git",
                        book, previous], check=True)
        current = h.load(repo, book, head)
        delta = h.changes(h.load(repo, previous, history[1]), current)
    out = ROOT / "report"
    out.mkdir(exist_ok=True)
    path = ROOT / "profile/finding"
    guides = {k: (path / (k + ".md")).read_text(encoding="utf-8") for k in GUIDES}
    summary, info = report(current, delta, (path / "findings.tex").read_text(encoding="utf-8"),
                           guides, rebuild(out))
    wording, warnings = pr_wording.append_report(ROOT, head, out)
    summary += wording
    info["pr_wording"] = warnings
    if warnings or info["unmatched"] or not info["pdf_text_matches"]:
        print(f"::warning::{len(warnings)} PR wording flags, {len(info['unmatched'])} unmatched "
              f"HTT references, PDF text matches = {info['pdf_text_matches']}. See the run summary.")
    (out / "checks.json").write_text(json.dumps(info, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (out / "README.md").write_text(summary, encoding="utf-8")


if __name__ == "__main__":
    main()
