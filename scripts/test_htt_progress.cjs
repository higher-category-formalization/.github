"use strict";

const test = require("node:test");
const assert = require("node:assert/strict");
const HTT = require("../docs/ledger.js");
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

test("the resolution projection follows the ledger and gives no credit to unfinished entries", () => {
  const after = HTT.parseLedger(csv);
  assert.equal(HTT.scenarios({sha, after}).allResolved, 0);
  after.get("1.1.1.1").status = "refuted";
  const {candidates, withCorrections, allResolved} = HTT.scenarios({sha, after});
  assert.equal(allResolved, 1);
  assert.equal(withCorrections, null);
  assert.equal(candidates.size, 0);
  assert.equal(HTT.summarize(after.values()).covered, 0);
});

test("correction candidates are revision-specific and counted once within the refuted set", () => {
  const pin = "49aa15618acb953ee3f1f2df92f300e5260f7d8f";
  const refs = [
    "1.1.5.9", "1.2.5.4", "2.1.2.11", "2.4.7.10", "3.1.3.5", "3.2.5.3", "4.1.2.3", "4.3.1.2",
    "5.3.2.6", "5.4.1.8", "5.4.5.11", "5.4.7.10", "5.4.7.11", "5.5.2.1", "5.5.4.3", "5.5.4.4",
    "6.3.5.6", "6.5.1.8", "6.5.1.15", "7.1.4.1", "7.1.6.2", "7.2.3.3", "7.2.4.15", "A.1.5.4",
    "A.2.9.10", "A.2.9.14", "A.2.9.15", "A.2.9.16", "A.2.9.17", "A.2.9.19", "A.2.9.20",
    "A.2.9.23", "A.2.9.26", "A.3.2.20", "A.3.5.8", "A.3.5.10", "A.3.6.7"
  ];
  const after = new Map(refs.map(id => [id, {status: "refuted"}]));
  for (const [status, size] of [["proved", 1461], ["reused", 60], ["planned", 154], ["refuted", 18]]) {
    for (let i = 0; i < size; i++) after.set(status + i, {status});
  }
  const before = HTT.summarize(after.values());
  const proposal = HTT.scenarios({sha: pin, after});
  assert.equal(before.covered, 1521);
  assert.equal(before.total, 1730);
  assert.equal(proposal.candidates.size, 37);
  assert.match(proposal.candidates.get("7.2.4.15"), /HeytingVanishing\.lean#L3990$/);
  assert.equal(proposal.withCorrections, 1558);
  assert.equal(proposal.allResolved, 1576);
  assert.deepEqual(HTT.summarize(after.values()), before);
  assert.equal(HTT.scenarios({sha, after}).withCorrections, null);
  after.get("6.5.1.8").status = "proved";
  assert.equal(HTT.scenarios({sha: pin, after}).candidates.size, 0);
  assert.equal(HTT.scenarios({sha: pin, after}).allResolved, 1576);
  after.delete("6.5.1.8");
  assert.equal(HTT.scenarios({sha: pin, after}).withCorrections, null);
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
