# HTT planning estimate for Lane E

Run this locally to compare the Book selected by the Hub with Book main and a documented subset of open PRs. This is an optional aid to the integrator. It never posts a notice, starts a build, changes a review or modifies a queue. No workflow runs this tool. Keep intake files and reports outside public repositories and workflow artifacts.

## Read the queue

Use Python 3.11+, Git, an authenticated GitHub CLI and a trusted local Book checkout. Reuse the objects prepared for [batch preflight](https://github.com/higher-category-formalization/higher-topos-theory/blob/main/docs/batch-preflight.md). The tool imports the [reviewed Book helper](https://github.com/higher-category-formalization/higher-topos-theory/blob/49aa15618acb953ee3f1f2df92f300e5260f7d8f/tools/batch_preflight.py) only after checking its digest. Inspect any new version before updating the digest. Never run a helper from a contributor branch.

With local copies of main, the Hub selection and the current open PR heads available, run

```sh
python3 -B tools/lane_e/estimate.py --book /path/to/trusted/Book
```

The first pass lists proposed transitions and holds. The estimate is unavailable until the operator supplies a confirmed input set. If a head is missing, refresh local objects using the existing preflight procedure. Input changes during collection invalidate the run. Keep a copy with its exact base if you intend to compare it with a future integration.

## Confirm a scope

Use the [Staging handoff](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/2737), exact PR or Hub review, and current prerequisite records. Pass a local JSON file with `--intake /private/path/intake.json`. Use open Book PR numbers as keys. This example shows the fields for a single record.

```json
{
  "123": {
    "base": "<full Book main SHA>",
    "head": "<full open head SHA>",
    "reviewed": "<full SHA the reviewer examined>",
    "review": "<permalink to a Book PR review or a Hub or Book comment>",
    "handoff": "<permalink to a handoff comment naming the PR URL and exact head>",
    "parents": [],
    "confirmed": false
  }
}
```

List every required open parent by number, including semantic dependencies outside Git ancestry. Supply a record for each parent. A merged parent belongs in the main comparison. Set `confirmed` to true only after checking the handoff, scope, both review verdicts, independence, dependencies and outstanding objections for these exact revisions. The tool checks links and revisions. It cannot interpret a verdict or recognize every implicit dependency.

Missing records, ambiguous ancestry, conflicts, incomplete or changed evidence, drafts, uncertain mergeability and unresolved parents keep a PR outside the estimate. A changed head requires confirmation even after a tree-preserving rebase. Review hints are textual. Check imported assumptions, definitions, statements and proof dependencies separately. The estimate deduplicates identical rows, holds competing versions and accounts for losses. It grants no credit for refutations or partial work. Never prioritize contributions by this number alone.

## Compare after integration

For a parent-first handoff containing the base, candidate, tree and exact head list, add `--compare HANDOFF_COMMENT_URL LANDED_COMMIT_SHA`. The comparison checks membership, tree identity and the shared base, then compares the candidate with the actual first integration commit on that base. This is a retrospective check. Assess forecast accuracy separately against the report saved before integration. Compare several batches before considering a public metric.

Run offline tests with `python3 -B -m unittest discover -s tools/lane_e`.
