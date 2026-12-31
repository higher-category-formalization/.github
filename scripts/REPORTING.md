# What changes when a formalization advances?

Use this map to distinguish published automation from proposed work. A PR link describes a change under review. For scheduled reports check that the workflow exists on main and has a successful scheduled run. The [publication check](../.github/workflows/publication-health.yml) compares both. A passing PR test alone does not establish deployment.

## Publication and evidence

| Input or event | Update | Trigger and owner |
| --- | --- | --- |
| A child repository advances | Compare the Hub pin with child main for all seven public mounts and link the diff | Publication check every six hours. Only Integration can select a new pin. |
| The Hub mounts proof changes | Refresh the declaration inventory, README figures, chapter tables and four book charts | [Hub integration](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/automation/workflows/integration.md). Publication checks compare coverage, totals, revision links and chart labels. |
| A reader opens the HTT progress explorer | Load the current ledger and compare it with the historical reference, including correction candidates | [Reader #33](https://github.com/higher-category-formalization/.github/pull/33) on demand. Recheck the live reader and packaged download every six hours when present. |
| Public work units change | Refresh lane counts, review backlog and rolling completion windows without taking claims | [Queues #38](https://github.com/higher-category-formalization/.github/pull/38) every three hours. The dated Hub queue is a separate snapshot. |
| A public report appears or changes | Classify book, paper or implementation, extract a summary and available printed page and rebuild the guides, overview and issue index | [Findings intake #45](https://github.com/higher-category-formalization/.github/pull/45) every six hours and on editorial changes. |
| No corresponding report exists | Compare all three ledgers with guides, inspect the mounted declaration inventory and look for merged PR leads | [Evidence candidates #47](https://github.com/higher-category-formalization/.github/pull/47) in the same refresh. Keep candidates outside report totals. |
| Evidence or a PR status changes | Compare HTT claims and scopes, check editorial PR references and rebuild the PDF for review | [Passage matching #35](https://github.com/higher-category-formalization/.github/pull/35) and [editorial checks #39](https://github.com/higher-category-formalization/.github/pull/39) every twelve hours. Inspect the proposed patch and rebuilt PDF before publication. |
| A reader responds or a reviewed claim changes | Collect public links from all guides, flag changes and keep the two frozen HTT samples distinct | [Review inbox #41](https://github.com/higher-category-formalization/.github/pull/41) every twelve hours. Use [the credit procedure](../profile/REVIEW.md) for evidence and consent. |
| Lean statements change | Compare the current Book with the dated reliability report and selected declarations | [Reliability #40](https://github.com/higher-category-formalization/.github/pull/40) every six hours. Preserve the original snapshot. |
| Shared library changes | Compare the two latest Riehl–Verity and Cisinski mounts, including their chapter totals and affected passages | [Shared books #42](https://github.com/higher-category-formalization/.github/pull/42) every six hours. |
| Rzk sources, checker or Lean bridge change | Compare source manifests and public typecheck, replay and interpretation evidence separately | [Synthetic evidence #43](https://github.com/higher-category-formalization/.github/pull/43) every twelve hours. No proof run or resumption of a paused track. |
| A batch is being considered | Deduplicate proposed ledger changes and identify inputs needing review | [Local staging aid #44](https://github.com/higher-category-formalization/.github/pull/44) on demand. Keep internal projections out of public counts. |
| A frozen release or a public human attribution is proposed | Reproduce counts and review the evidence and scope at a fixed revision | [Release procedure](../profile/reliability/RELEASE.md). Changes require an explicit decision. |

## Reading the publication check

Open the [Actions summary](https://github.com/higher-category-formalization/.github/actions/workflows/publication-health.yml). The job is read-only and uses one fixed Hub revision. It checks the profile counts at its checkout and reads the three ledgers and the HA catalog and metadata at their mounted revisions. For HA it compares reviewed statements and verified proofs with the Hub README, [dashboard](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/generated/progress.md#higher-algebra-in-lean) and chart. For HTT it checks ledger resolution and proof coverage separately. Hub CI checks the historical series.

The job also reports the age of the Hub's queue snapshot. A snapshot older than a day is highlighted. Different child and Hub revisions may be intentional.

The report distinguishes absent proposals, disabled workflows, missing scheduled results, failed runs and successes older than two intervals. A new workflow may still be waiting for its first scheduled run. A run that predates a schedule change only confirms the old schedule. If an installed job fails or appears overdue, inspect its run and the source revision before retrying it. A scheduled check cannot observe its own suspension. Missing data or a changed schema requires inspection. Never infer mathematical completion, credit, consent, lane readiness or permission to merge from this report.
