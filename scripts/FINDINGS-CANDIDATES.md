# What appears under Evidence awaiting review

The [Findings refresh](../.github/workflows/findings.yml) checks three sources every six hours. Open the corresponding guide from [Findings](../profile/FINDINGS.md) and expand the list at the end. A candidate is a pointer to inspect. It awards no credit and is excluded from all report counts.

| Source | What readers see | When a lead disappears |
| --- | --- | --- |
| Hub-selected HTT, Riehl–Verity and Cisinski ledgers | Each refuted entry without a matching passage in that book, with its printed page and exact ledger row | A report names the passage or the ledger status changes. An issue label is unnecessary. |
| Mounted Lean and Rzk inventory | A source file with a declaration name suggesting a counterexample or refutation | The editorial guide cites the path or all matching names, or the declaration disappears. |
| Merged public PRs in the seven child repositories | A link when a title signals a counterexample, refutation, unsoundness or an explicit finding | The editorial guide links the PR or its title no longer matches. |

For an unresolved case, read the linked evidence, look for an existing report and follow [the reporting instructions](README.md#reporting-a-finding). Extend the existing report when it covers the same claim. A file and a PR can point to the same argument. Title and name searches miss unmarked prose and can return examples unrelated to a source error. Use a structured finding for reliable routing. The bridge and semantics paths of rzk-lean-core go to the bridge guide. Other checker files go to Rzk and mRsk. Higher Algebra and directed type theory leads go to Papers.

Source coordinates are checked against a fixed edition. An unexpected schema, edition change, missing repository, incomplete search or failed download stops publication before any guides are written. Inspect the workflow log. Never change a coordinate digest without comparing the editions. A later successful scan reads the whole outstanding set even if several integrations occurred between runs.
