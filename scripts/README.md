# Maintaining the findings index

The [organization profile](../profile/README.md) links to [Findings from Formalization](../profile/FINDINGS.md). The [workflow](../.github/workflows/findings.yml) runs daily at 00:17 UTC (09:17 JST). You can also run it from the Actions tab on `main`.

## Reporting a finding

Apply the Hub’s [`source:erratum` label](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues?q=is%3Aissue%20label%3Asource%3Aerratum) to flag a source discrepancy. The index includes public open and closed issues across the organization with this label. It also searches titles for the terms in [`TOPICS`](findings.py), including “counterexample”, “missing hypothesis” and “Rzk bug”. Reports mentioned only in comments, pull requests or proof files need a matching issue to appear. Search results are deduplicated by repository and issue number.

The job proposes an index of reports. A reviewer should check the classification, relevance and linked evidence. A new entry starts as **Unverified**. To record machine evidence, add the repository and issue number to `EVIDENCE` in `findings.py` with a scoped label and a proof or regression link. Check the actual hypotheses and conclusion before recording a proof. A test of a checker rule only supports the tested case. Neither issue closure nor a review label proves a mathematical claim.

## Running locally

Use Python 3.11 or newer and an authenticated GitHub CLI. Run these commands at the repository root.

```sh
python3 -m unittest discover -s scripts
python3 scripts/findings.py
git diff -- profile/FINDINGS.md
```

The generator replaces only the text between the two findings markers. Edit the surrounding explanations by hand. The generator stops on missing markers, empty results, incomplete searches or a query exceeding GitHub’s 1,000-result limit. Split a query before retrying if it hits that limit.

## Publishing and recovery

The job needs GitHub Actions enabled and permission for the repository’s `GITHUB_TOKEN` to create pull requests. Check **Settings → Actions → General → Workflow permissions → Allow GitHub Actions to create and approve pull requests** and the organization policy if creation fails. The workflow only creates proposals and requests review. It never approves or merges them.

An unchanged index produces no PR. When there is a change, the job pushes only the index update to an `automation/findings-*` branch and requests review from **@kotonagusi**. While an update is open, the next run checks for a missed review request and leaves the diff intact. Further changes are collected after the PR closes. Closing without merging suppresses an identical proposal. A later different proposal can include the same reports, so correct the source issue or the selection rules for permanent exclusions.
