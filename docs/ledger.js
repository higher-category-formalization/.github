"use strict";

// Both the published chart and this reader follow the Hub's selected Book commit.
const HTT = (() => {
  const baseline = "bc5b14c375e2f96467bddb248483541777a63b6f";
  const raw = "https://raw.githubusercontent.com/higher-category-formalization/";
  const progress = raw + "synthetic-and-analytic-higher-categories/main/okf/generated/progress.md";
  const ledger = sha => raw + "higher-topos-theory/" + sha + "/docs/ledger.csv";
  const header = "ref,kind,subsection,pdf_page,printed_page,status,lean_declarations,notes";
  const openStatuses = ["planned", "blocked", "deferred", "external"];
  const statuses = ["proved", "reused", "refuted", "excluded", ...openStatuses];
  const isOpen = entry => openStatuses.includes(entry.status);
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
    const counts = Object.fromEntries(statuses.map(status => [status, 0]));
    counts.total = 0;
    for (const entry of entries) {
      counts[entry.status]++;
      counts.total++;
    }
    counts.covered = counts.proved + counts.reused;
    counts.resolved = counts.covered + counts.refuted + counts.excluded;
    counts.unfinished = counts.total - counts.resolved;
    return counts;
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

  return {baseline, progress, ledger, readReport, parseLedger, isOpen, summarize, check, compare, update};
})();
if (typeof module !== "undefined") module.exports = HTT;
