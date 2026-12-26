"use strict";

// Both the published chart and this reader follow the Hub's selected Book commit.
const HTT = (() => {
  const baseline = "bc5b14c375e2f96467bddb248483541777a63b6f";
  const raw = "https://raw.githubusercontent.com/higher-category-formalization/";
  const progress = raw + "synthetic-and-analytic-higher-categories/main/okf/generated/progress.md";
  const ledger = sha => raw + "higher-topos-theory/" + sha + "/docs/ledger.csv";
  const header = "ref,kind,subsection,pdf_page,printed_page,status,lean_declarations,notes";
  const statuses = ["proved", "reused", "refuted", "planned", "blocked"];
  const number = value => Number(value.replaceAll(",", ""));

  function readReport(markdown) {
    const section = markdown.replaceAll("\r\n", "\n").split(/^## /m)
      .find(s => s.startsWith("Higher Topos Theory in Lean\n")) || "";
    const totals = section.match(/\*\*\d+(?:\.\d+)?%\*\* \(([\d,]+) \/ ([\d,]+)\)/);
    const counts = section.match(/^([\d,]+) proved · ([\d,]+) reused · ([\d,]+) refuted · /m);
    const pins = [...section.matchAll(/\]\(https:\/\/github\.com\/higher-category-formalization\/higher-topos-theory\/blob\/([a-f0-9]{40})\/docs\/ledger\.csv\)/g)];
    if (!totals || !counts || pins.length !== 1) throw Error("The Hub report format has changed.");
    return {
      sha: pins[0][1], covered: number(totals[1]), total: number(totals[2]),
      proved: number(counts[1]), reused: number(counts[2]), refuted: number(counts[3])
    };
  }

  // Track physical lines for GitHub permalinks, including multiline quoted notes.
  function parseLedger(csv) {
    const text = csv.replace(/^\uFEFF/, "").replace(/\r\n?/g, "\n");
    if (!text.startsWith(header + "\n")) throw Error("Unexpected ledger header.");
    const rows = new Map();
    let pos = header.length + 1, line = 2;
    const field = /(?:"((?:[^"]|"")*)"|([^",\n]*))(,|\n|$)/y;
    while (pos < text.length) {
      const start = line, fields = [];
      let match;
      do {
        field.lastIndex = pos;
        match = field.exec(text);
        if (!match) throw Error("Invalid CSV near line " + line + ".");
        pos = field.lastIndex;
        line += match[0].split("\n").length - 1;
        fields.push(match[2] ?? match[1].replaceAll('""', '"'));
      } while (match[3] === ",");
      const [id, kind, subsection, pdf, page, status, names, notes] = fields;
      if (fields.length !== 8 || !/^(?:\d+|[A-Z])(?:\.\d+)+$/.test(id) || rows.has(id)
          || !kind || !statuses.includes(status)) throw Error("Invalid ledger row at line " + start + ".");
      rows.set(id, {id, chapter: id.split(".")[0], kind, subsection, pdf, page,
        status, names, notes, line: start});
    }
    if (!rows.size) throw Error("Empty ledger.");
    return rows;
  }

  function summarize(entries) {
    const counts = {proved: 0, reused: 0, planned: 0, blocked: 0, refuted: 0, total: 0};
    for (const entry of entries) {
      counts[entry.status]++;
      counts.total++;
    }
    counts.covered = counts.proved + counts.reused;
    counts.unfinished = counts.planned + counts.blocked;
    return counts;
  }

  // The December review located Lean code for these revised targets.
  // These links identify candidates only. A different Book needs its own review.
  const reviewedBook = "49aa15618acb953ee3f1f2df92f300e5260f7d8f";
  const targets = {
    "1.1.5.9": "HigherToposTheory/Chapter1/CoherentPosetHom.lean#L114",
    "1.2.5.4": "HigherToposTheory/Chapter1/TopologicalEquivalenceCore.lean#L218",
    "2.1.2.11": "HigherToposTheory/Chapter2/SectionHomotopies.lean#L65",
    "2.4.7.10": "HigherToposTheory/Chapter2/ArrowBifibrations.lean#L597",
    "3.1.3.5": "HigherToposTheory/Chapter3/CartesianEquivalenceCharacterization.lean#L48",
    "3.2.5.3": "HigherToposTheory/Chapter3/MappingSimplexRelativeNerve.lean#L169",
    "4.1.2.3": "HigherToposTheory/Chapter4/CofinalPushouts.lean#L270",
    "4.3.1.2": "HigherToposTheory/Chapter4/RelativeColimitEquivalence.lean#L163",
    "5.3.2.6": "HigherToposTheory/Chapter5/FilteredInitialFiber.lean#L190",
    "5.4.1.8": "HigherToposTheory/Chapter5/LocallySmallFunctorQuasicategories.lean#L281",
    "5.4.5.11": "HigherToposTheory/Chapter5/FilteredRestriction.lean#L321",
    "5.4.7.10": "HigherToposTheory/Chapter5/AccessibleIntersections.lean#L1299",
    "5.4.7.11": "HigherToposTheory/Chapter5/LimitClosedSectionCategories.lean#L994",
    "5.5.2.1": "HigherToposTheory/Chapter5/PrintedOppositeYonedaRestriction.lean#L1699",
    "5.5.4.3": "HigherToposTheory/Chapter5/SmallKanColimitEquivalences.lean#L438",
    "5.5.4.4": "HigherToposTheory/Chapter5/SmallFilteredSubposetsOfSpaces.lean#L401",
    "6.3.5.6": "HigherToposTheory/Chapter6/SliceClassifyingTopos.lean#L182",
    "6.5.1.8": "HigherToposTheory/Chapter6/TruncatedHomotopyDetection.lean#L235",
    "6.5.1.15": "HigherToposTheory/Chapter7/InfinityToposTruncationConnectivity.lean#L163",
    "7.1.4.1": "HigherToposTheory/Chapter7/SimplicialPresheafCellularModel.lean#L1909",
    "7.1.6.2": "HigherToposTheory/Chapter7/SmallProObjects.lean#L306",
    "7.2.3.3": "HigherToposTheory/Chapter7/CompactMetricTowerRealization.lean#L1235",
    "7.2.4.15": "HigherToposTheory/Chapter7/HeytingVanishing.lean#L3990",
    "A.1.5.4": "HigherToposTheory/Chapter1/LinearCellTrees.lean#L91",
    "A.2.9.10": "HigherToposTheory/Chapter1/ReedyLatchingEnlargement.lean#L217",
    "A.2.9.14": "HigherToposTheory/Chapter1/ReedyStagePushout.lean#L208",
    "A.2.9.15": "HigherToposTheory/Chapter1/ReedyStageExtensionEquivalence.lean#L3015",
    "A.2.9.16": "HigherToposTheory/Chapter5/ReedyInfinityStageExtension.lean#L258",
    "A.2.9.17": "HigherToposTheory/Chapter1/ReedyFactorizationNerve.lean#L282",
    "A.2.9.19": "HigherToposTheory/Chapter1/ReedyModelStructure.lean#L2216",
    "A.2.9.20": "HigherToposTheory/Chapter1/ReedySieveColimitComparison.lean#L509",
    "A.2.9.23": "HigherToposTheory/Chapter1/ReedyModelQuillenEquivalencesComplete.lean#L101",
    "A.2.9.26": "HigherToposTheory/Chapter1/ReedyCoendQuillenBifunctor.lean#L1139",
    "A.3.2.20": "HigherToposTheory/Chapter3/EnrichedModel/ExcellentTransfer.lean#L161",
    "A.3.5.8": "HigherToposTheory/Chapter3/EnrichedModel/FilteredLocalizationCrossRank.lean#L340",
    "A.3.5.10": "HigherToposTheory/Chapter3/EnrichedModel/FilteredHomotopyColimitCrossRank.lean#L799",
    "A.3.6.7": "HigherToposTheory/Chapter1/HomotopyColimitMultiplicationInvariance.lean#L337"
  };

  function scenarios({sha, after}) {
    const counts = summarize(after.values());
    const candidates = new Map(Object.entries(targets));
    if (sha !== reviewedBook || [...candidates.keys()].some(id => after.get(id)?.status !== "refuted")) {
      candidates.clear();
    }
    // The second scenario includes the first. Never add both to the baseline.
    return {
      candidates,
      withCorrections: candidates.size ? counts.covered + candidates.size : null,
      allResolved: counts.covered + counts.refuted
    };
  }

  function check(report, entries) {
    const counts = summarize(entries.values());
    for (const key of ["total", "proved", "reused", "covered", "refuted"]) {
      if (report[key] !== counts[key]) throw Error("The ledger and Hub totals disagree.");
    }
  }

  function compare(before, after) {
    return [...after.values()].map(entry => {
      const old = before.get(entry.id);
      const edits = [];
      if (old) {
        if (entry.names !== old.names) edits.push("Names");
        if (entry.notes !== old.notes) edits.push("Notes");
        if (["kind", "subsection", "pdf", "page"].some(k => old[k] !== entry[k])) edits.push("Source");
      }
      return {entry, old, edits};
    });
  }

  // An unchanged pin needs only the small report. Publish a replacement atomically.
  async function update(read, previous) {
    const report = readReport(await read(progress));
    if (previous && previous.sha === report.sha) {
      check(report, previous.after);
      return previous;
    }
    const [before, after] = await Promise.all([
      previous ? previous.before : read(ledger(baseline)).then(parseLedger),
      read(ledger(report.sha)).then(parseLedger)
    ]);
    check(report, after);
    return {sha: report.sha, before, after};
  }

  return {baseline, progress, ledger, readReport, parseLedger, summarize, scenarios, check, compare, update};
})();
if (typeof module !== "undefined") module.exports = HTT;
