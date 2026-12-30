"use strict";

const test = require("node:test");
const assert = require("node:assert/strict");
const HTT = require("../docs/ledger.js");
const Corrections = require("../docs/corrections.js");
const header = "ref,kind,subsection,pdf_page,printed_page,status,lean_declarations,notes\n";
const first = '1.1.1.1,Lemma,1.1.1,20,2,planned,,"A, ""B""\ncontinued"\n';
const second = "A.1.1.2,Remark,A.1.1,950,932,blocked,,\n";
const csv = header + first + second;
const updated = csv.replace("planned", "proved").replace("blocked", "refuted");
const sha = "a".repeat(40);
const url = "https://github.com/higher-category-formalization/higher-topos-theory/blob/";
const report = [
  "## Another book", "**92.1%** (92 / 100)",
  "## Higher Topos Theory in Lean", "**50.0%** (1 / 2)",
  "1 proved · 0 reused · 1 refuted · [HTT ledger](" + url + sha + "/docs/ledger.csv)",
  "## Another section", "[Other edition](" + url + HTT.baseline + "/docs/ledger.csv)"
].join("\n");

test("only a full HTT commit inside the HTT section selects the CSV", () => {
  const large = report.replace("1 / 2", "1,520 / 1,730")
    .replace("1 proved · 0", "1,460 proved · 60");
  assert.deepEqual(HTT.readReport(large.replaceAll("\n", "\r\n")),
    {sha, total: 1730, covered: 1520, proved: 1460, reused: 60, refuted: 1});
  for (const bad of [report.replace(sha, "main"), report.replace(url, url + "../"),
    report.replace("github.com/", "github.com.example/"), report.replace("Theory in Lean", "Theory"),
    report.replace("## Another section", "### Another section")]) {
    assert.throws(() => HTT.readReport(bad));
  }
});

test("quoted commas, escaped quotes, newlines, CRLF and separate physical line numbers", () => {
  const rows = HTT.parseLedger(csv.trimEnd().replaceAll("\n", "\r\n"));
  assert.equal(rows.get("1.1.1.1").notes, 'A, "B"\ncontinued');
  assert.equal(rows.get("A.1.1.2").line, 4);
  assert.equal(HTT.summarize(rows.values()).unfinished, 2);
});

test("fail closed on malformed ledgers", () => {
  for (const bad of [header, csv + second, csv.replace("kind", "type"), csv.replace("planned", "partial"),
    csv.replace('continued"', 'continued'), csv.replace('continued"', 'continued"extra'),
    csv.replace("blocked,,", "blocked,"), csv.replace("A.1.1.2", "")]) {
    assert.throws(() => HTT.parseLedger(bad));
  }
});

test("scope dispositions contribute to resolution or open work according to the status", () => {
  const statusRows = ["proved", "reused", "refuted", "excluded", "planned", "blocked", "deferred", "external"]
    .map((status, i) => `1.1.1.${i + 1},Lemma,1.1.1,20,2,${status},,\n`).join("");
  const rows = HTT.parseLedger(header + statusRows);
  const totals = HTT.summarize(rows.values());
  assert.equal(totals.total, 8);
  assert.equal(totals.covered, 2);
  assert.equal(totals.resolved, 4);
  assert.deepEqual([...rows.values()].filter(HTT.isOpen).map(row => row.status),
    ["planned", "blocked", "deferred", "external"]);
  assert.equal(totals.unfinished, 4);
});

test("compare by reference, preserving note-only edits, new entries and reordered rows", () => {
  const before = HTT.parseLedger(csv);
  const after = HTT.parseLedger(header + second + first.replace("continued", "edited") +
    second.replace("A.1.1.2", "A.1.1.3").replace("blocked", "reused"));
  const [moved, edited, added] = HTT.compare(before, after);
  assert.deepEqual(moved.edits, []);
  assert.equal(moved.old.line, 4);
  assert.equal(moved.entry.line, 2);
  assert.deepEqual(edited.edits, ["Notes"]);
  assert.equal(added.old, undefined);
  assert.equal(HTT.summarize(after.values()).covered, 1);
});

const anchor = "HigherToposTheory/Chapter1/CoherentPosetHom.lean";
const anchorBlob = "b5325c66d254b03076cb7bbca25a1b1bb4bac581";
const testPath = "HigherToposTheory/Chapter1/Repair.lean";
const note = "The corrected statement is proved in Lean.";
const proof = "namespace HigherToposTheory\n/-- Replacement. -/\ntheorem corrected : True := by trivial\nend HigherToposTheory";
const witness = "HigherToposTheory.not_original";
const target = "HigherToposTheory.corrected";
function fixture({blob = anchorBlob, text = proof, extra = [], original = csv} = {}) {
  const file = (path, sha) => ({type: "blob", mode: "100644", path, sha});
  const tree = {sha, truncated: false, tree: [
    file("docs/ledger.csv", sha), file(anchor, blob), file(testPath, sha)
  ]};
  const lean_files = [{path: "external/higher-topos-theory/" + testPath, decls: ["corrected", ...extra]}];
  const data = new Map([
    [HTT.ledger(Corrections.audit), original],
    [Corrections.treeURL(sha), JSON.stringify(tree)],
    [Corrections.inventoryURL, JSON.stringify({repos: [{name: "higher-topos-theory", lean_files}]})],
    [HTT.ledger(sha).replace("docs/ledger.csv", testPath), text]
  ]);
  return async url => {
    assert.ok(data.has(url), "Unexpected URL " + url);
    return data.get(url);
  };
}

test("a new refutation changes only the resolution bound until there is evidence", async () => {
  const after = HTT.parseLedger(csv);
  const check = () => Corrections.project({sha, after}, fixture());
  assert.equal((await check()).allResolved, 0);
  const row = after.get("1.1.1.1");
  Object.assign(row, {status: "refuted", names: witness, notes: "Counterexample proved."});
  const first = await check();
  assert.equal(first.allResolved, 1);
  assert.equal(first.withCorrections, 0);
  assert.equal(first.pending.size, 1);
  Object.assign(row, {notes: note, names: witness + " | " + target + " | " + target});
  const next = await check();
  assert.equal(next.withCorrections, 1);
  assert.equal(next.allResolved, 1);
  assert.equal(next.candidates.get(row.id), testPath + "#L3");
  assert.ok(next.detected.has(row.id));
  assert.equal(next.pending.size, 0);
  assert.equal(HTT.summarize(after.values()).covered, 0);
  row.status = "proved";
  assert.equal((await check()).withCorrections, 1);
  assert.equal((await check()).candidates.size, 0);
});

test("a refuted row can acquire a correction without changing status", async () => {
  const after = HTT.parseLedger(updated);
  const row = after.get("A.1.1.2");
  Object.assign(row, {notes: "The revised theorem is formalized.", names: target});
  const result = await Corrections.project({sha, after}, fixture({original: updated}));
  assert.equal(result.withCorrections, 2);
  assert.equal(result.detected.size, 1);
  assert.equal(row.status, "refuted");
});

test("an unrelated pin move preserves matching evidence, drift affects only its own entry", async () => {
  const original = header + second + "1.1.5.9,Example,1.1.5,40,23,refuted,,Scope\n";
  const after = HTT.parseLedger(original);
  const check = blob => Corrections.project({sha, after}, fixture({original, blob}));
  assert.equal((await check()).candidates.get("1.1.5.9"), anchor + "#L114");
  const stale = await check("c".repeat(40));
  assert.equal(stale.withCorrections, 0);
  assert.match(stale.pending.get("1.1.5.9"), /file changed/);
  after.get("1.1.5.9").notes = "Different scope";
  assert.match((await check()).pending.get("1.1.5.9"), /evidence changed/);
  after.get("1.1.5.9").status = "reused";
  assert.equal((await check()).allResolved, 1);
  assert.equal((await check()).candidates.size, 0);
});

test("ambiguous or incomplete evidence cannot enter the estimate", async () => {
  for (const [notes, names, options] of [
    ["The corrected statement is not yet proved.", target],
    ["The corrected statement is proved only for finite spaces.", target],
    ["The corrected result is proved. One clause remains open.", target],
    ["The corrected result may be proved in Lean.", target],
    ["A partial corrected version is proved.", target],
    ["Counterexample proved. A correction is proposed.", target],
    ["Corrected version proved by HigherToposTheory.other.", target],
    [note, ""], [note, witness], [note, target + " | HigherToposTheory.second"],
    [note, target, {extra: ["corrected"]}],
    [note, target, {text: proof.replace("HigherToposTheory", "Elsewhere")}],
    [note, target, {text: proof.replace("trivial", "sorry")}],
    [note, target, {text: proof.replace("theorem", "private theorem")}],
    [note, target, {text: "/- /- nested -/\n" + proof + "\n-/"}],
    [note, target, {text: proof.replace("corrected", "other")}]
  ]) {
    const after = HTT.parseLedger(updated);
    Object.assign(after.get("A.1.1.2"), {notes, names});
    const p = await Corrections.project({sha, after}, fixture(options));
    assert.equal(p.candidates.size, 0, notes + names + JSON.stringify(options));
    assert.equal(p.pending.size, 1);
    assert.equal(p.withCorrections, 1);
    assert.equal(p.allResolved, 2);
  }
});

test("unusable evidence never supplies a rate for a different revision", async () => {
  const after = HTT.parseLedger(updated);
  const read = fixture();
  for (const patch of [{truncated: true}, {sha: "c".repeat(40)}, {tree: []}]) {
    await assert.rejects(Corrections.project({sha, after}, async url => {
      const s = await read(url);
      return url === Corrections.treeURL(sha) ? JSON.stringify({...JSON.parse(s), ...patch}) : s;
    }), /Book/);
  }
  const fallback = Corrections.scenario(after, {unavailable: true});
  assert.equal(fallback.withCorrections, null);
  assert.equal(fallback.allResolved, 2);
  assert.equal(HTT.summarize(after.values()).covered, 1);
});

test("the 26 December survey counts each candidate once within the refuted set", async () => {
  const pin = "49aa15618acb953ee3f1f2df92f300e5260f7d8f";
  const refs = [
    "1.1.5.9", "1.2.5.4", "2.1.2.11", "2.4.7.10", "3.1.3.5", "3.2.5.3", "4.1.2.3", "4.3.1.2",
    "5.3.2.6", "5.4.1.8", "5.4.5.11", "5.4.7.10", "5.4.7.11", "5.5.2.1", "5.5.4.3", "5.5.4.4",
    "6.3.5.6", "6.5.1.8", "6.5.1.15", "7.1.4.1", "7.1.6.2", "7.2.3.3", "7.2.4.15", "A.1.5.4",
    "A.2.9.10", "A.2.9.14", "A.2.9.15", "A.2.9.16", "A.2.9.17", "A.2.9.19", "A.2.9.20",
    "A.2.9.23", "A.2.9.26", "A.3.2.20", "A.3.5.8", "A.3.5.10", "A.3.6.7"
  ];
  const after = new Map(refs.map(id => [id, {id, status: "refuted"}]));
  for (const [status, size] of [["proved", 1461], ["reused", 60], ["planned", 154], ["refuted", 18]]) {
    for (let i = 0; i < size; i++) after.set(status + i, {status});
  }
  const before = HTT.summarize(after.values());
  const proposal = await Corrections.project({sha: pin, after});
  assert.equal(before.covered, 1521);
  assert.equal(before.total, 1730);
  assert.equal(proposal.candidates.size, 37);
  assert.match(proposal.candidates.get("7.2.4.15"), /HeytingVanishing\.lean#L3990$/);
  assert.equal(proposal.withCorrections, 1558);
  assert.equal(proposal.allResolved, 1576);
  assert.deepEqual(HTT.summarize(after.values()), before);
  after.get("6.5.1.8").status = "proved";
  const changed = await Corrections.project({sha: pin, after});
  assert.equal(changed.candidates.size, 36);
  assert.equal(changed.withCorrections, 1558);
  assert.equal(changed.allResolved, 1576);
});

test("refresh follows changed pins and rejects a bad update without losing good data", async () => {
  const data = new Map([[HTT.progress, report], [HTT.ledger(HTT.baseline), csv], [HTT.ledger(sha), updated]]);
  const reads = [];
  const read = async url => { reads.push(url); return data.get(url); };
  const current = await HTT.update(read);
  assert.equal(current.sha, sha);
  assert.equal(reads.length, 3);
  assert.equal(await HTT.update(read, current), current);
  assert.deepEqual(reads.slice(3), [HTT.progress]);
  for (const [from, to] of [["1 proved", "0 proved"], ["1 refuted", "2 refuted"], ["1 / 2", "1 / 3"]]) {
    data.set(HTT.progress, report.replace(from, to));
    await assert.rejects(HTT.update(read, current), /disagree/);
  }
  const next = "b".repeat(40);
  data.set(HTT.progress, report.replace(sha, next));
  data.set(HTT.ledger(next), csv);
  await assert.rejects(HTT.update(read, current), /disagree/);
  assert.equal(current.after.get("1.1.1.1").status, "proved");
  data.set(HTT.ledger(next), updated.replace("continued", "edited"));
  const revision = await HTT.update(read, current);
  assert.equal(revision.sha, next);
  assert.equal(revision.before, current.before);
  assert.match(revision.after.get("1.1.1.1").notes, /edited/);
  await assert.rejects(HTT.update(async () => { throw Error("offline"); }, revision), /offline/);
});

if (process.env.CHECK_HTT_HUB) {
  test("the published Hub pin matches its source ledger", async () => {
    const snapshot = await HTT.update(async url => {
      const response = await fetch(url, {signal: AbortSignal.timeout(30000), redirect: "error"});
      assert.equal(response.status, 200);
      return response.text();
    });
    console.log(snapshot.sha, HTT.summarize(snapshot.after.values()));
  });
}
