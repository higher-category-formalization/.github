"use strict";
const fs = require("node:fs");
const {gzipSync} = require("node:zlib");
const {setTimeout: wait} = require("node:timers/promises");
const HTT = require("../docs/ledger.js");
const corrections = require("../docs/corrections.js");

async function read(url) {
  const headers = {};
  if (url.startsWith("https://api.github.com/") && process.env.GH_TOKEN)
    headers.Authorization = "Bearer " + process.env.GH_TOKEN;
  for (let attempt = 1; ; attempt++) {
    const r = await fetch(url, {headers, redirect: "error", signal: AbortSignal.timeout(30000)});
    if (r.ok) return r.text();
    const seconds = Number(r.headers.get("retry-after")) || 5 * attempt;
    if (attempt >= 3 || seconds > 60 || (r.status !== 429 && r.status < 500))
      throw Error(url + " HTTP " + r.status);
    await wait(seconds * 1000);
  }
}
async function build() {
  const report = HTT.readReport(await read(HTT.progress));
  const [before, after] = await Promise.all([HTT.baseline, report.sha].map(sha => read(HTT.ledger(sha))));
  const next = {sha: report.sha, before: HTT.parseLedger(before), after: HTT.parseLedger(after)};
  HTT.check(report, next.after);
  let evidence = null;
  try {
    const result = await corrections.project(next, read);
    evidence = {candidates: [...result.candidates], detected: [...result.detected], pending: [...result.pending]};
  } catch (e) {
    console.warn("::warning::Correction evidence unavailable", e.message);
  }
  const payload = {checked: new Date().toISOString(), baseline: HTT.baseline, report, before, after, evidence};
  const bytes = gzipSync(JSON.stringify(payload), {level: 9});
  fs.writeFileSync("docs/htt-v1.bin", bytes);
  console.log(report, bytes.length, "bytes", evidence?.candidates.length, "candidates");
}
build().catch(e => { console.error(e); process.exitCode = 1; });
