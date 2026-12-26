"use strict";

const $ = id => document.getElementById(id);
const fmt = n => n.toLocaleString("en-US");
const book = "https://github.com/higher-category-formalization/higher-topos-theory/blob/";
const file = sha => book + sha + "/docs/ledger.csv";
const examplesAt = "49aa15618acb953ee3f1f2df92f300e5260f7d8f";
const examples = {
  "7.3.4.2": ["Partial definition", "HigherToposTheory/Chapter7/LeftExactLocalizationFilteredColimits.lean#L313-L319"],
  "7.1.5.2": ["Kan condition", "HigherToposTheory/Chapter7/BaseChangeRealization.lean#L1526-L1535"],
  "6.5.1.15": ["Infinite degree", "Examples/InfinityConnectiveLocalizations.lean#L30-L47"]
};
const counterexamples = {
  "5.4.7.10": "HigherToposTheory/Chapter5/AccessibleSubcategoryNonRepleteRefutation.lean#L484",
  "5.4.7.11": "HigherToposTheory/Chapter5/LimitClosedSectionNonRepleteRefutation.lean#L601",
  "7.2.4.15": "HigherToposTheory/Chapter7/HeytingPushforwardCounterexample.lean#L3822",
  "A.2.9.23": "Examples/ReedyModelQuillenEquivalencesComplete.lean#L475",
  "A.3.2.20": "HigherToposTheory/Chapter3/EnrichedModel/ExcellentTransfer.lean#L407-L413",
  "A.3.5.8": "HigherToposTheory/Chapter3/EnrichedModel/FilteredLocalizationCrossRank.lean#L838",
  "A.3.5.10": "HigherToposTheory/Chapter3/EnrichedModel/FilteredHomotopyColimitCrossRank.lean#L1192",
  "A.3.6.7": "HigherToposTheory/Chapter1/HomotopyColimitMultiplicationCounterexample.lean#L278"
};
const label = {
  proved: "Proved", reused: "Reused", refuted: "Refuted",
  planned: "Planned", blocked: "Blocked", unfinished: "Unfinished"
};
const series = ["proved", "reused", "refuted", "unfinished"];
const covered = item => item?.status === "proved" || item?.status === "reused";
const gained = r => covered(r.entry) && !covered(r.old);
const refuted = r => r.old?.status !== "refuted" && r.entry.status === "refuted";
const edited = r => r.old?.status !== r.entry.status || r.edits.length > 0;
const revised = r => r.old?.status === r.entry.status && r.edits.length > 0;
const allRefuted = r => r.entry.status === "refuted";
const candidate = r => projections.candidates.has(r.entry.id);
const detected = r => projections.detected.has(r.entry.id);
const pending = r => projections.pending.has(r.entry.id);
const optionalFilter = test => [candidate, detected, pending].includes(test);
const filters = [
  ["All", () => true],
  ["Edited", edited],
  ["Newly covered", gained],
  ["New refutations", refuted],
  ["Same status, edited", revised],
  ["Unfinished", r => ["planned", "blocked"].includes(r.entry.status)],
  ["All refuted", allRefuted],
  ["Candidates", candidate],
  ["Auto-detected", detected],
  ["Needs review", pending]
];

let snapshot, projections, rows, filtered, offset = 0, mode = 0;
const pageSize = 12;

function make(tag, text = "", className = "") {
  const node = document.createElement(tag);
  node.textContent = text;
  node.className = className;
  return node;
}

function link(title, href) {
  const node = make("a", title);
  node.href = href;
  node.target = "_blank";
  node.rel = "noopener noreferrer";
  return node;
}

function bar(counts) {
  const node = make("div", "", "bars");
  node.title = series.map(s => label[s] + " " + fmt(counts[s])).join(" · ");
  node.setAttribute("role", "img");
  node.setAttribute("aria-label", node.title);
  for (const key of series) {
    const segment = make("i", "", key);
    segment.style.width = 100 * counts[key] / counts.total + "%";
    node.append(segment);
  }
  return node;
}

function showGroup(predicate) {
  resetFilters();
  mode = filters.findIndex(([, test]) => test === predicate);
  search();
  $("filters").children[mode].focus({preventScroll: true});
  $("explore").scrollIntoView();
}

function drawScenarios(now) {
  const {candidates, withCorrections, allResolved} = projections;
  function show(id, count) {
    if (count === null) {
      $(id).textContent = "Estimate unavailable";
      return;
    }
    const percent = (100 * count / now.total).toFixed(1) + "%";
    $(id).replaceChildren(make("strong", percent), fmt(count) + " / " + fmt(now.total));
  }
  $("scenarios").hidden = now.refuted === 0;
  $("candidateCase").hidden = !candidates.size;
  $("noCandidates").hidden = !!candidates.size;
  $("noCandidates").textContent = projections.unavailable
    ? "Could not check correction evidence. The next refresh will retry."
    : "No matching correction evidence was found.";
  $("triage").hidden = !projections.detected.size && !projections.pending.size;
  $("showDetected").hidden = !projections.detected.size;
  $("showPending").hidden = !projections.pending.size;
  $("showDetected").textContent = fmt(projections.detected.size) + " auto-detected";
  $("showPending").textContent = fmt(projections.pending.size) + " to review";
  $("showCandidates").textContent = fmt(candidates.size) + (candidates.size === 1 ? " proposed correction" : " proposed corrections");
  $("showRefuted").textContent = fmt(now.refuted) + (now.refuted === 1 ? " refuted entry" : " refuted entries");
  show("withCorrections", withCorrections);
  show("allResolved", allResolved);
}

function summary() {
  const before = HTT.summarize(snapshot.before.values());
  const now = HTT.summarize(snapshot.after.values());
  const percent = counts => (100 * counts.covered / counts.total).toFixed(1) + "%";
  $("percent").textContent = percent(now);
  $("fraction").textContent = `${fmt(now.covered)} of ${fmt(now.total)} proved or reused`;
  drawScenarios(now);
  $("mainBars").replaceChildren();
  for (const [title, counts] of [["24 Dec", before], ["Current", now]]) {
    const row = make("div", "", "barrow");
    row.append(make("b", title), bar(counts), make("strong", percent(counts)));
    $("mainBars").append(row);
  }
  $("legend").replaceChildren();
  for (const key of series) {
    const item = make("span", label[key] + " " + fmt(now[key]));
    item.prepend(make("i", "", key));
    $("legend").append(item);
  }
  const delta = now.covered - before.covered;
  const change = delta === 0 ? "No net change in coverage"
    : `${fmt(Math.abs(delta))} ${delta > 0 ? "more" : "fewer"} entries covered`;
  $("delta").replaceChildren(make("strong", change + " since 24 Dec. "),
    `${fmt(rows.filter(refuted).length)} entries were newly marked as refuted. ` +
    `${fmt(rows.filter(revised).length)} entries changed without a status change.`);
  const removed = [...snapshot.before.keys()].filter(id => !snapshot.after.has(id));
  const added = rows.filter(r => !r.old).length;
  $("population").textContent = added || removed.length
    ? `References changed. ${added} added and ${removed.length} removed. The table lists current entries.` +
      (removed.length ? " Removed references include " + removed.slice(0, 10).join(", ") + "." : "")
    : "";
  $("revision").textContent = "HTT · " + snapshot.sha.slice(0, 7);
  $("revision").href = $("current").href = file(snapshot.sha);
  $("current").hidden = false;
}

function resetFilters() {
  $("chap").value = $("kind").value = $("q").value = "";
  mode = 0;
}

function options(id, pairs) {
  const select = $(id), selected = select.value;
  select.length = 1;
  for (const [key, title] of pairs) select.add(new Option(title, key));
  if (pairs.has(selected)) select.value = selected;
}

function drawControls() {
  const chapters = new Map();
  const kinds = new Set();
  for (const {entry} of rows) {
    if (!chapters.has(entry.chapter)) chapters.set(entry.chapter, []);
    chapters.get(entry.chapter).push(entry);
    kinds.add(entry.kind);
  }
  $("chapters").replaceChildren();
  const choices = new Map();
  for (const [chapter, entries] of chapters) {
    const appendix = /^[A-Z]$/.test(chapter);
    const title = (appendix ? "Appendix " : "Chapter ") + chapter;
    choices.set(chapter, title);
    const c = HTT.summarize(entries);
    const button = make("button", "", "line");
    button.append(make("strong", (appendix ? "App. " : "Ch. ") + chapter), bar(c),
      make("span", `${c.covered} / ${c.total}   ${(100 * c.covered / c.total).toFixed(1)}%`, "num"));
    button.onclick = () => {
      resetFilters();
      $("chap").value = chapter;
      search();
      $("explore").scrollIntoView();
    };
    $("chapters").append(button);
  }
  options("chap", choices);
  options("kind", new Map([...kinds].sort().map(k => [k, k])));
  $("filters").replaceChildren();
  filters.forEach(([title, predicate], index) => {
    const count = rows.filter(predicate).length;
    const button = make("button", title + " " + fmt(count));
    button.hidden = optionalFilter(predicate) && !count;
    button.onclick = () => { mode = index; search(); };
    $("filters").append(button);
  });
  $("cases").replaceChildren();
  for (const [ref, [title]] of Object.entries(examples)) {
    if (!snapshot.after.has(ref)) continue;
    const button = make("button", ref + " " + title);
    button.onclick = () => {
      resetFilters();
      $("q").value = ref;
      search();
      const target = [...$("list").children].find(el => el.dataset.ref === ref);
      if (target) target.open = true;
      $("explore").scrollIntoView();
    };
    $("cases").append(button);
  }
}

function detail(row) {
  const {entry, old, edits} = row;
  const panel = make("details"), title = make("summary");
  panel.dataset.ref = entry.id;
  let status = label[entry.status];
  if (old && old.status !== entry.status) status = label[old.status] + " → " + status;
  const changed = edits.length ? edits.join(" + ") + " edited" : old?.status === entry.status ? "No changes" : "Status only";
  title.append(make("span", entry.id, "id"), make("span", `${entry.kind} · p. ${entry.page}`, "small"),
    make("span", status, "result" + (gained(row) ? " gained" : refuted(row) ? " rebut" : "")),
    make("span", old ? changed : "Added entry", "small"));
  panel.append(title);

  panel.ontoggle = () => {
    if (!panel.open || panel.children.length > 1) return;
    const div = make("div", "", "note");
    const source = (sha, item) => file(sha) + "?plain=1#L" + item.line;
    div.append(link("Displayed ledger", source(snapshot.sha, entry)));
    if (old) div.append(link("24 Dec ledger", source(HTT.baseline, old)));
    const example = examples[entry.id]?.[1] || counterexamples[entry.id];
    if (example) div.append(link("Lean example · 26 Dec 2026", book + examplesAt + "/" + example));
    if (candidate(row)) {
      div.append(link("Proposed correction in Lean", book + snapshot.sha + "/" + projections.candidates.get(entry.id)));
      const origin = detected(row) ? "Auto-detected from the ledger and Lean source." : "Located in the 26 December survey.";
      div.append(make("p", origin + " Check the scope of every disputed clause. This candidate adds no credit to reported coverage.", "hint"));
    }
    if (pending(row)) {
      div.append(make("p", projections.pending.get(entry.id) + " Excluded from the correction estimate pending review.", "hint"));
    }
    if (entry.id === "6.5.1.15") {
      div.append(link("Integer degrees · 26 Dec 2026", book + examplesAt +
        "/HigherToposTheory/Chapter7/InfinityToposTruncationConnectivity.lean#L156-L170"));
    }
    function describe(label, item) {
      div.append(make("h3", label), make("p", item.notes || "No note recorded."),
        make("div", item.names.split(" | ").join("\n") || "No declaration listed.", "name"));
    }
    describe("Displayed notes and declarations", entry);
    if (old && edits.length) describe(`24 Dec 2026 · ${old.kind} · p. ${old.page}`, old);
    panel.append(div);
  };
  return panel;
}

function render(expanded = new Set()) {
  const end = Math.min(offset + pageSize, filtered.length);
  $("count").textContent = filtered.length
    ? `${fmt(offset + 1)}–${fmt(end)} of ${fmt(filtered.length)} entries` : "No matching entries";
  $("prev").disabled = offset === 0;
  $("next").disabled = end === filtered.length;
  $("list").replaceChildren();
  for (const row of filtered.slice(offset, end)) {
    const panel = detail(row);
    if (expanded.has(row.entry.id)) panel.open = true;
    $("list").append(panel);
  }
  if (!filtered.length) $("list").append(make("p", "Clear the filters to show all entries.", "empty"));
}

function search(keepPage = false) {
  const expanded = new Set();
  if (keepPage) {
    for (const el of $("list").querySelectorAll("details[open]")) expanded.add(el.dataset.ref);
  } else {
    offset = 0;
  }
  [...$("filters").children].forEach((button, i) => button.setAttribute("aria-pressed", i === mode));
  const q = $("q").value.trim().toLowerCase();
  const chapter = $("chap").value, kind = $("kind").value;
  filtered = rows.filter(row => {
    const {entry, old} = row;
    if (!filters[mode][1](row) || (chapter && entry.chapter !== chapter) || (kind && entry.kind !== kind)) return false;
    if (!q || entry.id.toLowerCase().startsWith(q)) return true;
    if (/^[0-9a.]+$/.test(q)) return false;
    return [entry.names, entry.notes, old?.names, old?.notes].some(s => s?.toLowerCase().includes(q));
  });
  if (offset >= filtered.length) offset = 0;
  render(expanded);
}

function display(next, estimate) {
  snapshot = next;
  projections = estimate;
  rows = HTT.compare(next.before, next.after);
  if (optionalFilter(filters[mode][1]) && !rows.some(filters[mode][1])) mode = 0;
  summary();
  drawControls();
  search(true);
  $("report").hidden = false;
}

async function read(url, signal = AbortSignal.timeout(30000)) {
  const result = await fetch(url, {
    credentials: "omit", redirect: "error", signal,
    cache: url === HTT.progress || url === Corrections.inventoryURL ? "no-store" : "default"
  });
  if (!result.ok) throw Error("GitHub returned HTTP " + result.status + ".");
  return result.text();
}

const period = 10 * 60 * 1000;
let lastAttempt = 0;
async function refresh(manual = false) {
  if ($("refresh").disabled) return;
  $("refresh").disabled = true;
  lastAttempt = Date.now();
  const notice = $("sync");
  notice.className = "";
  notice.textContent = "Checking the Hub report…";
  try {
    const next = await HTT.update(read, snapshot);
    if (next !== snapshot || projections.unavailable || manual) {
      notice.textContent = "Matched Hub totals. Checking correction evidence…";
      let estimate;
      try {
        const timeout = AbortSignal.timeout(30000);
        estimate = await Corrections.project(next, url => read(url, timeout));
      } catch {
        // An optional evidence outage must never freeze the official counts
        // or leave a previous estimate next to a new revision.
        estimate = Corrections.scenario(next.after, {unavailable: true});
      }
      display(next, estimate);
    }
    const time = new Date().toISOString().slice(0, 16).replace("T", " ");
    notice.textContent = `Matched Hub totals at ${time} UTC · Checks every 10 minutes`;
  } catch (error) {
    const reason = error instanceof TypeError ? "Could not reach GitHub." : error.message;
    notice.className = "warning";
    const message = snapshot ? `Still showing HTT ${snapshot.sha.slice(0, 7)}.`
      : "Open the Hub progress report above or retry.";
    notice.textContent = `Update failed. ${reason} ${message}`;
  } finally {
    $("refresh").disabled = false;
  }
}

$("q").oninput = $("chap").onchange = $("kind").onchange = () => search();
$("clear").onclick = () => { resetFilters(); search(); };
$("showCandidates").onclick = () => showGroup(candidate);
$("showRefuted").onclick = () => showGroup(allRefuted);
$("showDetected").onclick = () => showGroup(detected);
$("showPending").onclick = () => showGroup(pending);
$("prev").onclick = () => { offset -= pageSize; render(); };
$("next").onclick = () => { offset += pageSize; render(); };
$("baseline").href = file(HTT.baseline);
$("refresh").onclick = () => refresh(true);
$("refresh").hidden = false;
refresh();
setInterval(() => { if (!document.hidden) refresh(); }, period);
document.addEventListener("visibilitychange", () => {
  if (!document.hidden && Date.now() - lastAttempt >= period) refresh();
});
