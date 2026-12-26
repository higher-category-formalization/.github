"use strict";

// Projections only. Book and chapter coverage always come from HTT.summarize.
const Corrections = ((ledger) => {
  const audit = "49aa15618acb953ee3f1f2df92f300e5260f7d8f";
  // Each proposed repair in the audit has a source location and a Git blob ID.
  // The ID lets us check the whole file without downloading each one.
  const anchors = {
    "1.1.5.9": ["HigherToposTheory/Chapter1/CoherentPosetHom.lean#L114", "b5325c66d254b03076cb7bbca25a1b1bb4bac581"],
    "1.2.5.4": ["HigherToposTheory/Chapter1/TopologicalEquivalenceCore.lean#L218", "5af4375810d2e81c3dee4aed12d009ae1784c3a6"],
    "2.1.2.11": ["HigherToposTheory/Chapter2/SectionHomotopies.lean#L65", "2de3354da5fb4bcc592934aacd479f8b28f8c708"],
    "2.4.7.10": ["HigherToposTheory/Chapter2/ArrowBifibrations.lean#L597", "181378f249cbd83ca33767817f83676ab08065a6"],
    "3.1.3.5": ["HigherToposTheory/Chapter3/CartesianEquivalenceCharacterization.lean#L48", "b1e1661870e8b0953365fd02e3a58df8506a8893"],
    "3.2.5.3": ["HigherToposTheory/Chapter3/MappingSimplexRelativeNerve.lean#L169", "d29ae2ca510c09d99d0905fe2a8086ee69ae8aeb"],
    "4.1.2.3": ["HigherToposTheory/Chapter4/CofinalPushouts.lean#L270", "b89a7ee79bfac50e27a4d390fb560661d2e11678"],
    "4.3.1.2": ["HigherToposTheory/Chapter4/RelativeColimitEquivalence.lean#L163", "e7616486e856c8cfa0a44f053553f6de829a854f"],
    "5.3.2.6": ["HigherToposTheory/Chapter5/FilteredInitialFiber.lean#L190", "468db2b5018b93e6e90e5203bb08cdd9cce36fff"],
    "5.4.1.8": ["HigherToposTheory/Chapter5/LocallySmallFunctorQuasicategories.lean#L281", "977d33b0a005fb1cee0c7c4857f70a8af6f49366"],
    "5.4.5.11": ["HigherToposTheory/Chapter5/FilteredRestriction.lean#L321", "c74017c5f9caaaef05b538cbc24c1d5e4eaca487"],
    "5.4.7.10": ["HigherToposTheory/Chapter5/AccessibleIntersections.lean#L1299", "0b740be165cb1643252557d8ed9ee973fd5ddb06"],
    "5.4.7.11": ["HigherToposTheory/Chapter5/LimitClosedSectionCategories.lean#L994", "7b1800a0a28ecb4f7adb37476d14b4d62258b16a"],
    "5.5.2.1": ["HigherToposTheory/Chapter5/PrintedOppositeYonedaRestriction.lean#L1699", "1fc4770f8cebe1b4691b750222dd52d6930d103e"],
    "5.5.4.3": ["HigherToposTheory/Chapter5/SmallKanColimitEquivalences.lean#L438", "cf3d4db8c8bd2ef8266eb975dedf2792f5942fb8"],
    "5.5.4.4": ["HigherToposTheory/Chapter5/SmallFilteredSubposetsOfSpaces.lean#L401", "08dc386296c14f821fd149e9c0ba18c190e88b12"],
    "6.3.5.6": ["HigherToposTheory/Chapter6/SliceClassifyingTopos.lean#L182", "e53e45731dbd1637a0cd24bd49805a653f428425"],
    "6.5.1.8": ["HigherToposTheory/Chapter6/TruncatedHomotopyDetection.lean#L235", "b579f0d3beb3bc6d18c09c23a3ca5fb4af863bfd"],
    "6.5.1.15": ["HigherToposTheory/Chapter7/InfinityToposTruncationConnectivity.lean#L163", "cc7c6fefdf11b06228c1c05ad98ca1ee56df0eb3"],
    "7.1.4.1": ["HigherToposTheory/Chapter7/SimplicialPresheafCellularModel.lean#L1909", "ec40fb9d0e3bb294e87e98d88b1cbae92f652dab"],
    "7.1.6.2": ["HigherToposTheory/Chapter7/SmallProObjects.lean#L306", "da1aebbe8afdcff9480b5c1bbc236a609d5cde35"],
    "7.2.3.3": ["HigherToposTheory/Chapter7/CompactMetricTowerRealization.lean#L1235", "3772e9b8bb09ea360b3f2562ac7011dee9e21574"],
    "7.2.4.15": ["HigherToposTheory/Chapter7/HeytingVanishing.lean#L3990", "227e420eb2e3830fcfcca046433f8f1ff9d6ff01"],
    "A.1.5.4": ["HigherToposTheory/Chapter1/LinearCellTrees.lean#L91", "6bc6a0216774bcda6fc1ba1543fc80e736fafc51"],
    "A.2.9.10": ["HigherToposTheory/Chapter1/ReedyLatchingEnlargement.lean#L217", "0dcdb6bddf63665b5e36e57777a92ad0ba457413"],
    "A.2.9.14": ["HigherToposTheory/Chapter1/ReedyStagePushout.lean#L208", "148b917280beb24d03d1a7952ef75a6a4f931e79"],
    "A.2.9.15": ["HigherToposTheory/Chapter1/ReedyStageExtensionEquivalence.lean#L3015", "1af06e82e4166fb9be1eb9776b1220670d354f4f"],
    "A.2.9.16": ["HigherToposTheory/Chapter5/ReedyInfinityStageExtension.lean#L258", "b0540e4a7d05ecd8c621d3ec2a35c5aa040221db"],
    "A.2.9.17": ["HigherToposTheory/Chapter1/ReedyFactorizationNerve.lean#L282", "bfb91ae666449190cc9e6bb57f2bd4c80f4a2036"],
    "A.2.9.19": ["HigherToposTheory/Chapter1/ReedyModelStructure.lean#L2216", "2772c7eaf06cc1b7b044caaa657f15311e8ad9a7"],
    "A.2.9.20": ["HigherToposTheory/Chapter1/ReedySieveColimitComparison.lean#L509", "76fd36975f1b69ffbcc825528a3dbb9fa5cbb46a"],
    "A.2.9.23": ["HigherToposTheory/Chapter1/ReedyModelQuillenEquivalencesComplete.lean#L101", "51e59df3b2af8a9d8a06b2b24579b2da9c4da8b1"],
    "A.2.9.26": ["HigherToposTheory/Chapter1/ReedyCoendQuillenBifunctor.lean#L1139", "8de64554e98cfac7256a562ce2e1c8e06e37322c"],
    "A.3.2.20": ["HigherToposTheory/Chapter3/EnrichedModel/ExcellentTransfer.lean#L161", "2b7484d77fbe3334a1e159b3d2f89effe52246a4"],
    "A.3.5.8": ["HigherToposTheory/Chapter3/EnrichedModel/FilteredLocalizationCrossRank.lean#L340", "fd58d31a06d4ae88a2d5cf389f151e58ede22c1e"],
    "A.3.5.10": ["HigherToposTheory/Chapter3/EnrichedModel/FilteredHomotopyColimitCrossRank.lean#L799", "eadcfb71430e800064377b536db7045ec2bfb70f"],
    "A.3.6.7": ["HigherToposTheory/Chapter1/HomotopyColimitMultiplicationInvariance.lean#L337", "90a0cf9cf5cfed2845077c90fd3af48adc740b93"]
  };

  const treeURL = sha => "https://api.github.com/repos/higher-category-formalization/higher-topos-theory/git/trees/" + sha + "?recursive=1";
  const inventoryURL = ledger.progress.replace("progress.md", "inventory.json");
  const prefix = "external/higher-topos-theory/";
  const sameSource = (a, b) => b && ["kind", "subsection", "pdf", "page"]
    .every(k => a[k] === b[k]);
  const sameRow = (a, b) => sameSource(a, b) && a.status === b.status && a.names === b.names && a.notes === b.notes;

  // The Book has no machine-readable "corrected" status. Look for an explicit
  // positive report and a matching declaration, never just the word "refuted".
  function proofNames(entry) {
    if (!entry || entry.status !== "refuted") return [];
    const notes = (entry.notes || "").replace(/,? not counted toward printed coverage/gi, "");
    if (/\b(?:partial(?:ly)?|conditional(?:ly)?|unfinished|incomplete|pending|unproved|unverified|conjectur\w*|sorry|todo|admit\w*)\b/i.test(notes) ||
        /\b(?:remain\w*|still)\s+(?:open|missing|unresolved)|\b(?:not|never)\s+(?:yet\s+)?(?:proved|checked|formalized)/i.test(notes)) return [];
    const sentences = notes.split(/[.!?;]\s+|\n/).filter(s =>
      !/\b(?:not|no|only|if|could|might|may|would|will|should|must|unless|cannot|without|unproved|refuted|counterexamples?|fails?|false|proposed|planned|open|attempt|goal|assuming)\b/i.test(s) &&
      (/\b(?:corrected|revised|repaired|amended|replacement|correction)\b.{0,85}\b(?:proved|proven|formalized|formalised|verified|machine-checked)\b/i.test(s) ||
       /\b(?:prove[ds]?|formali[sz]e[ds]?|verified)\s+(?:the\s+)?(?:corrected|revised|repaired|amended|replacement|correction)\b/i.test(s)));
    if (!sentences.length) return [];
    const names = new Set();
    for (const raw of entry.names.split("|")) {
      const name = raw.trim();
      if (!/^HigherToposTheory\.[\p{L}\p{M}\d_'.]+$/u.test(name) ||
          /counterexample|refut|failure|(?:^|[._])(?:not|false|fails?|obstruction)(?:[._]|$)/i.test(name)) continue;
      names.add(name);
    }
    // A named target in the note must agree with the declaration field.
    if (names.size <= 1 && !sentences.some(s => s.includes("HigherToposTheory."))) return [...names];
    return [...names].filter(n => sentences.some(s =>
      s.split(/[^\p{L}\p{M}\d._']/u).some(word => word.replace(/\.$/, "") === n) ||
      s.includes("`" + n.split(".").at(-1) + "`")));
  }

  function filesAt(json, sha) {
    const tree = JSON.parse(json);
    if (tree.sha !== sha || tree.truncated !== false || !Array.isArray(tree.tree)) throw Error("Incomplete Book tree.");
    const files = new Map();
    for (const f of tree.tree) {
      if (f.type === "blob" && f.mode === "100644" && /^[a-f0-9]{40}$/.test(f.sha)) files.set(f.path, f.sha);
    }
    if (!files.has("docs/ledger.csv")) throw Error("Missing Book ledger.");
    return files;
  }

  // The Hub inventory is a search hint. Only the specific Book revision can
  // supply evidence. Reject ambiguous short names, examples and unsafe paths.
  function locations(json, wanted, files) {
    const repo = JSON.parse(json).repos.find(r => r.name === "higher-topos-theory");
    if (!repo?.lean_files?.length) throw Error("Missing Book inventory.");
    const found = new Map();
    for (const file of repo.lean_files) {
      if (!file.path.startsWith(prefix)) continue;
      const path = file.path.slice(prefix.length);
      if (!/^HigherToposTheory\/(?:[A-Za-z0-9_]+\/)*[A-Za-z0-9_]+\.lean$/.test(path) || !files.has(path)) continue;
      for (const decl of file.decls) {
        const name = decl.split(".").at(-1);
        if (wanted.has(name)) found.set(name, found.has(name) ? null : path);
      }
    }
    return found;
  }

  function theoremLine(source, name) {
    // A text check, not a Lean build. Require a public theorem or lemma with
    // a proof body. Ignore commented-out declarations and nested comments.
    let depth = 0;
    const clean = source.replace(/\/-|-\/|--[^\n]*|"(?:\\.|[^"\\])*"|[^"\/\n-]+|./g, token => {
      if (token === "/-") { depth++; return " "; }
      if (token === "-/") { depth--; return " "; }
      if (depth || token.startsWith("--") || token.startsWith('"')) return token.replace(/[^\n]/g, " ");
      return token;
    });
    if (depth !== 0 || /\b(?:sorry|admit|axiom)\b/.test(clean)) return null;
    const matches = [...clean.matchAll(/^[ \t]*(?:@\[[^\]\n]*\][ \t]+)*(?:public[ \t]+)?(?:theorem|lemma)\s+([\p{L}\p{M}\d._']+)/gmu)]
      .filter(m => m[1].split(".").at(-1) === name.split(".").at(-1));
    if (matches.length !== 1) return null;
    const at = matches[0].index;
    const scopes = [];
    for (const m of clean.slice(0, at).matchAll(/^[ \t]*(?:(?:public|noncomputable)[ \t]+)?(namespace|section|end)\b(?:[ \t]+([\p{L}\p{M}\d._']+))?/gmu)) {
      if (m[1] === "end") scopes.pop();
      else scopes.push(m[1] === "namespace" ? m[2] : "");
    }
    if ([...scopes, matches[0][1]].filter(Boolean).join(".") !== name) return null;
    const body = clean.slice(at).split(/\n(?=\S)/, 1)[0];
    return /:=\s*\S/.test(body) ? clean.slice(0, at).split("\n").length : null;
  }

  function scenario(after, {candidates = new Map(), detected = new Set(), pending = new Map(), unavailable = false} = {}) {
    const counts = ledger.summarize(after.values());
    return {candidates, detected, pending, unavailable,
      withCorrections: unavailable ? null : counts.covered + candidates.size,
      allResolved: counts.covered + counts.refuted};
  }

  async function project({sha, after}, read) {
    const rows = [...after.values()].filter(r => r.status === "refuted");
    if (!rows.length) return scenario(after);
    const candidates = new Map(), detected = new Set(), pending = new Map();
    if (sha === audit) {
      for (const row of rows) if (anchors[row.id]) candidates.set(row.id, anchors[row.id][0]);
      return scenario(after, {candidates});
    }
    if (!/^[a-f0-9]{40}$/.test(sha)) throw Error("Invalid Book revision.");
    const [original, files] = await Promise.all([
      read(ledger.ledger(audit)).then(ledger.parseLedger),
      read(treeURL(sha)).then(text => filesAt(text, sha))
    ]);
    const searches = new Map();
    for (const row of rows) {
      const id = row.id, previous = original.get(id), anchor = anchors[id];
      if (previous && !sameSource(row, previous)) {
        pending.set(id, "The source reference or edition changed.");
        continue;
      }
      if (sameRow(row, previous)) {
        if (!anchor) continue;
        const [place, blob] = anchor;
        if (files.get(place.split("#")[0]) === blob) candidates.set(id, place);
        else pending.set(id, "The previously cited Lean file changed or moved.");
        continue;
      }
      pending.set(id, previous?.status === "refuted" ? "The ledger evidence changed." : "New refutation since the correction survey.");
      const old = proofNames(previous);
      const names = proofNames(row);
      if (names.length === 1 && !old.includes(names[0])) searches.set(id, names[0]);
    }
    if (searches.size) {
      const wanted = new Set([...searches.values()].map(n => n.split(".").at(-1)));
      const found = locations(await read(inventoryURL), wanted, files);
      const sources = new Map();
      for (const [id, name] of searches) {
        const path = found.get(name.split(".").at(-1));
        if (!path) continue;
        if (!sources.has(path)) sources.set(path, await read(ledger.ledger(sha).replace("docs/ledger.csv", path)));
        const line = theoremLine(sources.get(path), name);
        if (!line) continue;
        candidates.set(id, path + "#L" + line);
        detected.add(id);
        pending.delete(id);
      }
    }
    return scenario(after, {candidates, detected, pending});
  }

  return {audit, treeURL, inventoryURL, project, scenario};
})(typeof module !== "undefined" ? require("./ledger.js") : HTT);
if (typeof module !== "undefined") module.exports = Corrections;
