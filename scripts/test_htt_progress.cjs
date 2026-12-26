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
