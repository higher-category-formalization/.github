"""Rebuild the public, pinned HTT source map from local Git objects."""
import argparse
from collections import Counter
import csv
import io
from pathlib import Path
import re
import subprocess

BOOK = "bc5b14c375e2f96467bddb248483541777a63b6f"
BASE = "https://github.com/higher-category-formalization/higher-topos-theory/blob/" + BOOK
OUTPUT = Path(__file__).resolve().parents[1] / "profile/reliability/DEFINITIONS.md"
# Ledger ref, source module, short name, question for a human reader.
TARGETS = [
    ("1.1.2.4", "Chapter1/Quasicategories", "quasicategory_iff_innerHornFilling",
     "Are precisely the inner horns quantified over? This row locates the comparison theorem."),
    ("1.1.5.14", "Chapter1/GeometricEnrichedComparison", "IsCategoricalEquivalence",
     "Which homotopy enrichment and notion of equivalence are used?"),
    ("1.2.13.4", "Chapter2/InfinityColimits", "IsInfinityLimit",
     "Is the vertex final in the overcategory of the diagram?"),
    ("1.2.13.4", "Chapter2/InfinityColimits", "IsInfinityColimit",
     "Is the vertex initial in the undercategory of the diagram?"),
    ("2.0.0.3", "Chapter2/OneSidedFibrationDuality", "IsRightFibration",
     "Which outer horn is included?"),
    ("2.1.2.2", "Chapter2/UndercategoryLeftFibration", "simplicialUndercategoryProjection",
     "Which join factor does the projection retain?"),
    ("2.4.2.1", "Chapter2/CartesianFibrations", "IsCartesianFibration",
     "Is the target vertex fixed in the lift?"),
    ("4.1.1.1", "Chapter4/Cofinality", "IsCofinal",
     "Does the quantifier cover every right fibration in the stated universe?"),
    ("4.1.3.1", "Chapter1/WeakContractibility", "IsWeaklyContractible",
     "Is a Kan hypothesis imposed on the input? This row locates a use of the definition."),
    ("5.3.1.7", "Chapter5/Filtered", "IsKappaFiltered",
     "How is the cardinal bound on nondegenerate simplices represented?"),
    ("5.5.0.1", "Chapter6/SlicePresentability", "IsPresentableQuasicategory",
     "What is still needed to identify the accessibility condition?"),
    ("6.1.0.4", "Chapter6/GeometricMorphismComposition", "IsInfinityTopos",
     "In which universe is the indexing category small? Which composite preserves colimits?"),
]
PILOT = {"IsCofinal", "simplicialUndercategoryProjection", "IsWeaklyContractible"}
PILOT_URL = ("https://github.com/higher-category-formalization/higher-topos-theory/"
             "blob/195bbc6d26210add7c545b3c7f768681be7fe8ca/docs/statement-fidelity.md")


def generate(book):
    def git(*args):
        return subprocess.check_output(["git", "-C", book, *args], text=True)

    data = git("show", BOOK + ":docs/ledger.csv")
    ledger = {r["ref"]: r for r in csv.DictReader(io.StringIO(data))}
    counts = Counter(r["status"] for r in ledger.values())
    print("Ledger", len(ledger), sorted(counts.items()))
    lines = [
        "# HTT definitions and selected dependencies", "",
        f"[Report](README.md) · [Book ledger at {BOOK[:7]}]({BASE}/docs/ledger.csv) · "
        f"[Three-definition pilot]({PILOT_URL})", "",
        "The **ledger** column concerns the numbered passage. **Inspection** records the scope of "
        "the dedicated AI-assisted pilot. None of the twelve rows carries a human audit verdict here. "
        "A dash means this register contains no dedicated inspection for that row.", "",
        "**Other files** counts other Book Lean files containing the short name as a word, "
        "including comments and namesakes. Implicit uses may be missed. Use this to find places to "
        "look. The arrows below follow selected source references, independently of these counts.", "",
        "| HTT | Book declaration | Ledger | Other files | Inspection | Question |",
        "| --- | --- | --- | ---: | --- | --- |",
    ]
    for ref, module, name, question in TARGETS:
        path = f"HigherToposTheory/{module}.lean"
        src = git("show", BOOK + ":" + path)
        pattern = rf"^(?:@\[expose\] )?(?:def|abbrev|theorem) {re.escape(name)}\s"
        line, = [i for i, text in enumerate(src.splitlines(), 1)
                 if re.match(pattern, text + " ")]
        if not any(d.strip().split(".")[-1] == name
                   for d in ledger[ref]["lean_declarations"].split("|")):
            raise ValueError(f"Check ledger mapping for {ref} / {name}")
        hits = git("grep", "-l", "-F", "-w", name, BOOK, "--", "HigherToposTheory/*.lean")
        others = set(hits.splitlines()) - {BOOK + ":" + path}
        audit = f"[AI reading]({PILOT_URL})" if name in PILOT else "—"
        lines.append(f"| {ref} | [`{name}`]({BASE}/{path}#L{line}) | {ledger[ref]['status']} "
                     f"| {len(others)} | {audit} | {question} |")
    lines += ["", "## Selected paths through the Book", "",
              "Read each arrow from a prerequisite to a use. These paths omit other premises. "
              "The lower two paths show why an error in the printed Kan claim does not invalidate "
              "the separate weak contractibility theorem.", "", "```mermaid", "flowchart TD"]
    proofs = [
        ("Chapter4/Cofinality", 61, 63, "IsCofinal", ["IsRightFibration"]),
        ("Chapter4/QuillenTheoremA", 103, 106, "isCofinal_iff_isWeaklyContractible_pullback",
         ["IsCofinal", "simplicialUndercategoryProjection", "IsWeaklyContractible"]),
        ("Chapter5/DiagonalCofinal", 388, 396, "isKappaFiltered_of_isCofinal_functorDiagonal",
         ["isCofinal_iff_isWeaklyContractible_pullback"]),
        ("Chapter5/DiagonalCofinal", 543, 550, "isCofinal_functorDiagonal_of_isKappaFiltered",
         ["isCofinal_iff_isWeaklyContractible_pullback"]),
        ("Chapter5/DiagonalCofinal", 555, 560, "isKappaFiltered_iff_isCofinal_functorDiagonal",
         ["isKappaFiltered_of_isCofinal_functorDiagonal", "isCofinal_functorDiagonal_of_isKappaFiltered"]),
        ("Chapter5/FilteredInitialFiber", 190, 195, "isWeaklyContractible_initialFiber_of_isCartesianFibration",
         ["IsCartesianFibration", "IsKappaFiltered", "IsWeaklyContractible"]),
        ("Chapter5/FilteredInitialFiber", 236, 241, "exists_isKappaFiltered_isCartesianFibration_initialFiber_not_kanComplex",
         ["IsCartesianFibration", "IsKappaFiltered"]),
    ]
    labels = ["Cofinality", "4.1.3.1 · Theorem A", "Diagonal implies filtered",
              "Filtered implies diagonal cofinal", "5.3.1.22 · Equivalence",
              "5.3.2.6 · Weak contractibility", "5.3.2.6 · Non-Kan example"]
    links = []
    for (module, start, end, caller, uses), label in zip(proofs, labels, strict=True):
        path = f"HigherToposTheory/{module}.lean"
        src = git("show", BOOK + ":" + path).splitlines()
        fragment = "\n".join(src[start-1:end])
        for name in [caller, *uses]:
            if not re.search(rf"\b{re.escape(name)}\b", fragment):
                raise ValueError(f"Check {name} in {module} lines {start}–{end}")
        lines.append(f'    {caller}["{label}"]')
        for name in uses:
            lines.append(f"    {name} --> {caller}")
        links.append(f"- [{label}]({BASE}/{path}#L{start}-L{end})")
    lines += ["```", "", "### Inspect the sources", "", *links, "",
              "For 5.3.1.22 the two implications invoke opposite directions of Theorem A. "
              "The final equivalence depends on them indirectly and retains the regular cardinal "
              "and diagram size hypotheses. For 5.3.2.6 compare the assumptions and the actual "
              "fiber in the two statements before drawing conclusions about a particular application."]
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("book", type=Path)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    result = generate(args.book)
    if args.write:
        OUTPUT.write_text(result, encoding="utf-8")
    elif OUTPUT.read_text(encoding="utf-8") != result:
        raise SystemExit("Definition map differs from pinned sources")
