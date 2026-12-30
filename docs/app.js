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
  excluded: "Out of scope", planned: "Planned", blocked: "Blocked",
  deferred: "Deferred", external: "External input", unfinished: "Open"
};
const series = ["refuted", "excluded", "proved", "reused", "unfinished"];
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
  ["Open", r => HTT.isOpen(r.entry)],
  ["All refuted", allRefuted],
  ["Candidates", candidate],
  ["Auto-detected", detected],
  ["Needs review", pending]
];

const validSizes = new Set(["20", "50", "200", "1000", "all"]);
let snapshot, projections, rows, filtered, offset = 0, mode = 0, pageSizeSetting = "50";
let reviewByRef = new Map();

function reviewHrefFor(ref) {
  if (reviewByRef.has(ref)) return "review.html#" + encodeURIComponent(reviewByRef.get(ref));
  return "review.html#search?work=htt&q=" + encodeURIComponent(ref);
}

function effectivePageSize() {
  if (pageSizeSetting === "all") return Math.max(1, filtered.length);
  return Number(pageSizeSetting) || 50;
}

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
  $("filters").children[mode].focus({ preventScroll: true });
  $("explore").scrollIntoView();
}

function drawScenarios(now) {
  const { candidates, withCorrections, allResolved } = projections;
  function show(id, count) {
    if (count === null) {
      $(id).textContent = "Estimate unavailable";
      return;
    }
    const percent = (100 * count / now.total).toFixed(1) + "%";
    $(id).replaceChildren(make("strong", percent), fmt(count) + " / " + fmt(now.total));
  }
  $("projectionPanel").hidden = now.refuted === 0;
  $("candidateCase").hidden = !candidates.size;
  $("noCandidates").hidden = !!candidates.size;
  $("noCandidates").textContent = projections.unavailable
    ? "Could not check correction evidence. The next publication will retry."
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
  const percent = ({resolved, total}) => resolved === total
    ? "100%" : Math.min(100 * resolved / total, 99.9).toFixed(1) + "%";
  $("percent").textContent = percent(now);
  $("fraction").textContent = `${fmt(now.resolved)} of ${fmt(now.total)} resolved`;
  $("proofCoverage").textContent = `Lean proof coverage ${(100 * now.covered / now.total).toFixed(1)}% · `
    + `${fmt(now.covered)} of ${fmt(now.total)} proved or reused`;
  drawScenarios(now);
  $("mainBars").replaceChildren();
  for (const [title, counts] of [["24 Dec", before], ["Current", now]]) {
    const row = make("div", "", "barrow");
    row.append(make("b", title), bar(counts), make("strong", percent(counts)));
    $("mainBars").append(row);
  }
  $("legend").replaceChildren();
  for (const key of series) {
    if (!now[key] && !before[key]) continue;
    const item = make("span", label[key] + " " + fmt(now[key]));
    item.prepend(make("i", "", key));
    $("legend").append(item);
  }
  const delta = now.covered - before.covered;
  const change = delta === 0 ? "No net change in coverage"
    : `${fmt(Math.abs(delta))} ${delta > 0 ? "more" : "fewer"} entries covered`;
  $("delta").replaceChildren(make("strong", change + " since 24 Dec. "),
    `${fmt(rows.filter(refuted).length)} newly refuted. ` +
    `${fmt(rows.filter(revised).length)} edited without status change.`);
  const removed = [...snapshot.before.keys()].filter(id => !snapshot.after.has(id));
  const added = rows.filter(r => !r.old).length;
  $("population").textContent = added || removed.length
    ? `References changed. ${added} added and ${removed.length} removed.` +
      (removed.length ? " Removed: " + removed.slice(0, 10).join(", ") + "." : "")
    : "";
  $("revision").textContent = "HTT · " + snapshot.sha.slice(0, 7);
  $("revision").href = file(snapshot.sha);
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
  for (const { entry } of rows) {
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
    button.dataset.chapter = chapter;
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
}

function detail(row) {
  const { entry, old, edits } = row;
  const panel = make("details"), title = make("summary");
  panel.dataset.ref = entry.id;
  let status = label[entry.status];
  if (old && old.status !== entry.status) status = label[old.status] + " → " + status;
  const changed = edits.length ? edits.join(" + ") + " edited" : old?.status === entry.status ? "No changes" : "Status only";
  let statusNode;
  if (entry.status === "refuted") {
    statusNode = make("a", status, "result" + (refuted(row) ? " rebut" : "") + " review-link");
    statusNode.href = reviewHrefFor(entry.id);
    statusNode.title = "Open in Review";
    statusNode.onclick = ev => {
      ev.stopPropagation();
      statusNode.href = reviewHrefFor(entry.id);
    };
  } else {
    statusNode = make("span", status, "result" + (gained(row) ? " gained" : refuted(row) ? " rebut" : ""));
  }
  title.append(make("span", entry.id, "id"), make("span", `${entry.kind} · p. ${entry.page}`, "small"),
    statusNode,
    make("span", old ? changed : "Added entry", "small"));
  panel.append(title);

  panel.ontoggle = () => {
    if (!panel.open || panel.children.length > 1) return;
    const div = make("div", "", "note");
    const source = (sha, item) => file(sha) + "?plain=1#L" + item.line;
    div.append(link("Displayed ledger", source(snapshot.sha, entry)));
    if (old) div.append(link("24 Dec ledger", source(HTT.baseline, old)));
    if (entry.status === "refuted" || reviewByRef.has(entry.id)) {
      const rev = make("a", reviewByRef.has(entry.id) ? "Open in Review" : "Search in Review", "review-link");
      rev.href = reviewHrefFor(entry.id);
      const ic = make("span", "open_in_new", "material-symbols-outlined is-18");
      ic.setAttribute("aria-hidden", "true");
      rev.append(ic);
      div.append(rev);
    }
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
    function describe(heading, item) {
      div.append(make("h3", heading), make("p", item.notes || "No note recorded."),
        make("div", item.names.split(" | ").join("\n") || "No declaration listed.", "name"));
    }
    describe("Displayed notes and declarations", entry);
    if (old && edits.length) describe(`24 Dec 2026 · ${old.kind} · p. ${old.page}`, old);
    panel.append(div);
    if (window.MathJax && window.MathJax.typesetPromise) {
      window.MathJax.typesetPromise([div]).catch(() => {});
    }
  };
  return panel;
}

function pageSequence(current, total) {
  if (total <= 9) return Array.from({ length: total }, (_, i) => i + 1);
  const pages = new Set([1, 2, total - 1, total]);
  for (let p = current - 2; p <= current + 2; p++) {
    if (p >= 1 && p <= total) pages.add(p);
  }
  const sorted = [...pages].sort((a, b) => a - b);
  const out = [];
  for (let i = 0; i < sorted.length; i++) {
    if (i > 0 && sorted[i] - sorted[i - 1] > 1) out.push("…");
    out.push(sorted[i]);
  }
  return out;
}

function fillPageNumbers(containerId, currentPage, totalPages) {
  const container = $(containerId);
  container.replaceChildren();
  if (totalPages <= 1) return;
  const size = effectivePageSize();
  for (const item of pageSequence(currentPage, totalPages)) {
    if (item === "…") {
      container.append(make("span", "…", "page-ellipsis"));
      continue;
    }
    const btn = make("button", String(item));
    btn.type = "button";
    if (item === currentPage) btn.setAttribute("aria-current", "page");
    btn.onclick = () => {
      offset = (item - 1) * size;
      render();
      $("explore").scrollIntoView();
    };
    container.append(btn);
  }
}

function render(expanded = new Set()) {
  const size = effectivePageSize();
  const totalPages = Math.max(1, Math.ceil(filtered.length / size));
  const currentPage = Math.min(totalPages, Math.floor(offset / size) + 1);
  offset = (currentPage - 1) * size;
  const end = Math.min(offset + size, filtered.length);
  const summaryText = filtered.length
    ? `${fmt(offset + 1)}–${fmt(end)} of ${fmt(filtered.length)} entries`
    : "No matching entries";
  $("count").textContent = $("countBottom").textContent = summaryText;
  const noPrev = currentPage <= 1 || !filtered.length;
  const noNext = currentPage >= totalPages || !filtered.length;
  $("prev").disabled = $("prevBottom").disabled = noPrev;
  $("next").disabled = $("nextBottom").disabled = noNext;
  fillPageNumbers("pageNums", currentPage, totalPages);
  fillPageNumbers("pageNumsBottom", currentPage, totalPages);
  saveView();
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
    const { entry, old } = row;
    if (!filters[mode][1](row) || (chapter && entry.chapter !== chapter) || (kind && entry.kind !== kind)) return false;
    if (!q || entry.id.toLowerCase().startsWith(q)) return true;
    if (/^[0-9a.]+$/.test(q)) return false;
    return [entry.names, entry.notes, old?.names, old?.notes].some(s => s?.toLowerCase().includes(q));
  });
  if (offset >= filtered.length) offset = 0;
  render(expanded);
}

function display(next, estimate) {
  const initial = !snapshot;
  snapshot = next;
  projections = estimate;
  rows = HTT.compare(next.before, next.after);
  if (optionalFilter(filters[mode][1]) && !rows.some(filters[mode][1])) mode = 0;
  summary();
  drawControls();
  if (initial) restoreView();
  search(true);
  $("report").hidden = false;
  if (initial && location.hash.length > 1) $("explore").scrollIntoView();
}

const period = 30 * 60 * 1000;
const dataURL = new URL("htt-v1.bin", location.protocol === "file:"
  ? "https://higher-category-formalization.github.io/.github/" : location.href).href;
let lastAttempt = 0, checked = "", cache;

function saveView() {
  const params = new URLSearchParams();
  for (const id of ["q", "chap", "kind"]) if ($(id).value) params.set(id, $(id).value);
  if (mode) params.set("filter", filters[mode][0]);
  if (pageSizeSetting !== "50") params.set("size", pageSizeSetting);
  const size = effectivePageSize();
  if (offset && size > 0) params.set("page", Math.floor(offset / size) + 1);
  const hash = params.size ? "#" + params : "";
  if (location.hash !== hash) {
    try { history.replaceState(null, "", location.href.split("#")[0] + hash); } catch {}
  }
  for (const button of $("chapters").children)
    button.setAttribute("aria-pressed", button.dataset.chapter === $("chap").value);
}

function restoreView() {
  const params = new URLSearchParams(location.hash.slice(1));
  for (const id of ["q", "chap", "kind"]) {
    $(id).value = params.get(id) || "";
    if ($(id).selectedIndex === -1) $(id).selectedIndex = 0;
  }
  const sz = params.get("size");
  pageSizeSetting = validSizes.has(sz) ? sz : "50";
  $("pageSize").value = pageSizeSetting;
  mode = Math.max(0, filters.findIndex(([title]) => title === params.get("filter")));
  if ($("filters").children[mode].hidden) mode = 0;
  const page = Number(params.get("page"));
  const size = pageSizeSetting === "all" ? rows.length : Number(pageSizeSetting);
  offset = Number.isInteger(page) && page > 0 && page <= rows.length ? (page - 1) * size : 0;
}

function status(message, warning = false) {
  $("sync").className = warning ? "warning" : "";
  $("sync").textContent = message;
}

async function applyData(response, cached) {
  const stream = response.body.pipeThrough(new DecompressionStream("gzip"));
  const data = await new Response(stream).json();
  const { report, evidence } = data;
  if (data.baseline !== HTT.baseline || !/^[a-f0-9]{40}$/.test(report.sha) ||
      !Number.isFinite(Date.parse(data.checked)) || data.checked < checked) throw Error("Invalid snapshot");
  if (checked !== data.checked) {
    const next = { sha: report.sha, before: HTT.parseLedger(data.before), after: HTT.parseLedger(data.after) };
    HTT.check(report, next.after);
    const estimate = Corrections.scenario(next.after, evidence ? {
      candidates: new Map(evidence.candidates), detected: new Set(evidence.detected),
      pending: new Map(evidence.pending)
    } : { unavailable: true });
    if (!snapshot || snapshot.sha !== next.sha || projections.unavailable !== estimate.unavailable ||
        JSON.stringify(evidence) !== snapshot.evidence) {
      next.evidence = JSON.stringify(evidence);
      display(next, estimate);
    }
    checked = data.checked;
  }
  const stale = Date.now() - Date.parse(checked) > 3 * 60 * 60 * 1000;
  status((cached ? "Saved copy · " : stale ? "Update overdue · " : "") +
    "Hub verified " + checked.slice(0, 16).replace("T", " ") + " UTC", stale);
}

async function refresh() {
  if ($("refresh").disabled) return;
  $("refresh").disabled = true;
  $("refresh").textContent = "Checking…";
  lastAttempt = Date.now();
  try {
    const response = await fetch(dataURL, { cache: "no-cache", credentials: "omit", signal: AbortSignal.timeout(15000) });
    if (!response.ok) throw Error("Snapshot unavailable");
    const copy = cache && response.clone();
    await applyData(response, false);
    if (copy) await cache.put(dataURL, copy).catch(() => {});
  } catch {
    status(snapshot ? "Showing saved data from " + checked.slice(0, 16).replace("T", " ") +
      " UTC · Update unavailable" : "Could not load progress. Retry or open the Hub report above.", true);
  } finally {
    $("refresh").textContent = "Refresh";
    $("refresh").disabled = false;
  }
}

async function start() {
  try {
    cache = await caches.open("hcf-htt-v1");
    const saved = await cache.match(dataURL);
    if (saved) await applyData(saved, true);
  } catch { /* Private browsing or a damaged copy must not block the network. */ }
  $("refresh").hidden = false;
  refresh();
}

window.addEventListener("hashchange", () => {
  if (snapshot) { restoreView(); search(true); }
});

$("q").oninput = $("chap").onchange = $("kind").onchange = () => search();
$("pageSize").onchange = () => {
  pageSizeSetting = $("pageSize").value;
  offset = 0;
  render();
};
$("clear").onclick = () => { resetFilters(); search(); };
$("showCandidates").onclick = () => showGroup(candidate);
$("showRefuted").onclick = () => showGroup(allRefuted);
$("showDetected").onclick = () => showGroup(detected);
$("showPending").onclick = () => showGroup(pending);
$("prev").onclick = $("prevBottom").onclick = () => { offset = Math.max(0, offset - effectivePageSize()); render(); $("explore").scrollIntoView(); };
$("next").onclick = $("nextBottom").onclick = () => { offset += effectivePageSize(); render(); $("explore").scrollIntoView(); };
$("refresh").onclick = () => refresh();
fetch("review-data.json", { cache: "no-cache" })
  .then(r => (r.ok ? r.json() : null))
  .then(data => {
    if (!data?.entries) return;
    const map = new Map();
    for (const e of data.entries) {
      if (e.work !== "htt") continue;
      for (const ref of e.refs || []) map.set(ref, e.id);
    }
    reviewByRef = map;
  })
  .catch(() => {});
start();
setInterval(() => { if (!document.hidden) refresh(); }, period);
document.addEventListener("visibilitychange", () => {
  if (!document.hidden && Date.now() - lastAttempt >= period) refresh();
});
