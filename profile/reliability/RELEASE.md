# Reproducing the report and reviewing a release

[Snapshot](README.md) · [Definition map](DEFINITIONS.md) · [Book build instructions](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/README.md#build)

[Restore the 26 December source candidate](candidate/README.md) to inspect the later Book, its dependencies and the public Findings pages. The commands below reproduce the original 24 December pilot.

## Reproduce the published counts

Run from this profile repository at the report revision with Python 3.10+ and Git. These commands use a fresh Book checkout. The report distinguishes proposed revisions from adopted changes. The commands fetch any missing profile revisions by commit ID.

```sh
set -eu
org=https://github.com/higher-category-formalization
tmp=$(mktemp -d)
book=bc5b14c375e2f96467bddb248483541777a63b6f
guide=26867bb9fe7a85a88c182656df4b2eed7171014d
sample=d965545e82affdf857f815c69eb23be8d0509217
frame=3233defaa609ed4979554af04c6c60cc66719cc6
git init -q "$tmp/book"
git -C "$tmp/book" fetch --depth=1 "$org/higher-topos-theory.git" "$book"
git -C "$tmp/book" checkout --detach "$book"
python3 scripts/definition_map.py "$tmp/book"
for rev in "$guide" "$sample" "$frame"; do
    git cat-file -e "$rev^{commit}" 2>/dev/null || git fetch "$org/.github.git" "$rev"
done
git show "$guide:profile/finding/README.md" > "$tmp/guide.md"
git show "$frame:profile/finding/README.md" > "$tmp/frame.md"
git archive "$sample" scripts/audit.py profile/audit | tar -x -C "$tmp"
python3 "$tmp/scripts/audit.py" --verify-sample "$tmp/book/docs/ledger.csv" "$tmp/frame.md"
python3 - "$tmp" <<'PY'
from pathlib import Path
import csv, sys
tmp = Path(sys.argv[1])
guide = (tmp / "guide.md").read_text(encoding="utf-8")
htt = guide.split("### Jacob Lurie — Higher Topos Theory", 1)[1].split("\n### ", 1)[0]
rows = [r for r in htt.splitlines() if r.startswith("| [#")]
checks = ["[Machine]", "[Independent]", "[Human · "]
print("Reports", len(rows), "any", sum(any(c in r for c in checks) for r in rows))
for mark in checks + ["[Human · supported]"]:
    print(mark, sum(mark in r for r in rows))
for name in ["sample", "reviews", "prior"]:
    with (tmp / "profile/audit" / (name + ".csv")).open(newline="") as f:
        print(name, len(list(csv.DictReader(f))))
PY
```

Expect 1,730 ledger entries, 146 reports, 37 with evidence, 6 machine, 3 independent, 32 human, 32 supported, 40 sampled rows, zero new decisions and four prior checks. To inspect the map, follow each link and read the surrounding declarations. The script checks text at fixed lines. It cannot verify the meaning of that text.

## Reproduce the Lean evidence separately

Use the clean Book checkout above with Elan, Git and enough memory for Mathlib. The pinned toolchain is Lean 4.36.0. The [manifest](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/lake-manifest.json) pins Mathlib at fc4f59e5 and lean-formalizations at add9228c. The report does not claim a successful rebuild. Record command outputs, failed steps, runner OS, peak memory and elapsed time before publishing a build verdict.

```sh
(
    cd "$tmp/book"
    git rev-parse HEAD
    lake env lean --version
    python3 tools/generate_root.py --check
    lake exe cache get
    LEAN_NUM_THREADS=4 lake --wfail build
    lake env lean tests/AxiomAudit.lean
    git diff --exit-code -- lake-manifest.json lean-toolchain HigherToposTheory.lean
)
```

AxiomAudit covers declarations reachable through the Book root. Its allowlist is `propext`, `Classical.choice` and `Quot.sound`. For the independent source index check, use the Book instructions with the exact IAS input and Poppler. Record that result separately from a Lean build. Repeating those checks for a different revision requires its own evidence.

## Proposed publication checklist

This checklist is a proposal for review by the co-founders. It creates no automatic publication or merge rule.

- **Scope.** Fix the book edition, ledger revision, toolchain, dependency revisions, release date and scope of each headline result. Link hypotheses, definitions, conditional steps, counterexamples and unresolved issues. Keep special cases, repairs and reused work identifiable.
- **Checks.** Link the clean build log and axiom check for the released commit. Identify who independently compared the original passage to the formal statement. Record the exact revision and unresolved concerns. Label missing evidence explicitly. Recheck affected consumers when a shared definition changes.
- **AI disclosure.** Record which tasks used automation, the model and settings when known, what the human authors checked, and who takes responsibility for corrections. Distinguish public regressions, held-out tests and voluntary readings. Record conflicts of interest, prior involvement and any overlap between authors and reviewers.
- **Attribution.** Agree on authorship and contribution descriptions before submission. Ask contributors to approve their stated roles and public identifiers. A source check alone implies no responsibility for HCF or for a paper. Give individuals the option of no additional credit. Do not infer consent from a public comment.
- **Sources and privacy.** Check each license and preserve attribution for reused proofs. Cite the edition and minimal necessary passages. Keep private PDFs, email, participant identities and unpublished benchmark answers out of public artifacts. Obtain permission for any private material to be quoted.
- **Corrections.** Distinguish a suspected source discrepancy, a transcription error, an HCF error and a correction accepted by the author. For a disputed claim, publish the version, objection, evidence and present status. Obtain another independent reading. Record what changed with dates and affected results, preserving prior versions and linking any withdrawal.
- **Release decision.** Present the artifact list, remaining limitations and public wording for maintainer review. Publish only after approval. For an archival release, link immutable versions, a citation file and any issued DOI. This report announces no release or DOI.
