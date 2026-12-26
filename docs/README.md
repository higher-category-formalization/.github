# Interactive HTT progress

**[Open the interactive table](https://higher-category-formalization.github.io/.github/)** in your browser.

For a local copy, [download the reader (ZIP)](https://github.com/higher-category-formalization/.github/raw/refs/heads/main/docs/HTT-Progress.zip), extract it and open `HTT-Progress.html` in a current browser with an internet connection. You can keep the same file as the book progresses.

Choose a chapter or filter by entry type, status or change since [24 December 2026](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/docs/ledger.csv). Search by reference prefix, Lean declaration or note. Expand a row for the evidence and links to both ledger revisions.

The reader follows the [Hub report](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/generated/progress.md#higher-topos-theory-in-lean). When the Hub selects a new HTT revision, the reader fetches its ledger and checks the total, proved, reused, refuted and covered counts before updating. It checks on open, every ten minutes while visible and on return to an overdue tab. GitHub may cache the report for several minutes. A failed check leaves the last displayed revision on screen with a warning.

Only proved and reused entries count toward coverage. The [audit dashboard](https://github.com/higher-category-formalization/.github/blob/main/profile/audit/README.md) tracks reviews of the mathematical statements separately.

## How to read the projections

The reader keeps every numbered item in the denominator. The two scenarios use the same starting point as the Hub and chapter charts.

- **Formalization with corrections** asks what coverage would be if every listed candidate were accepted as a complete formalization of the corrected statement. Select the candidate count and expand an entry to inspect the Lean source.
- **Resolution progress** shows the upper bound if every currently refuted entry had an accepted correction or a documented omission approved by a human maintainer. This scenario includes the candidates above. Only resolution can count an omission.

Both scenarios leave the source statuses unchanged. A counterexample alone earns no additional coverage. An entry with several disputed clauses would need a decision on every clause and would count once.

## How corrections follow the Book

The [26 December survey](https://github.com/higher-category-formalization/higher-topos-theory/blob/49aa15618acb953ee3f1f2df92f300e5260f7d8f/docs/ledger.csv) located code for 37 proposed corrections among 55 refuted entries. On each new Hub revision the reader starts from the current proved and reused counts and checks each refuted reference separately.

1. **Existing candidates.** The reader carries over a survey candidate when its ledger row and the Git blob of its cited Lean file are unchanged. A changed source reference or file can put one item back into review. A reference that leaves the refuted set immediately leaves the candidate set.
2. **Auto-detected.** For new or changed rows, the reader looks for an explicit report of a proved correction and a newly identifiable target in the Lean declaration field. For example, a note might say “The corrected statement is proved by `HigherToposTheory.someTheorem`.” The [Hub inventory](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/generated/inventory.json) helps find a unique file. The reader checks the named theorem or lemma and the presence of a proof body in the selected Book commit. These candidates contribute to the projection only.
3. **Needs review.** This filter shows new refutations and changed evidence that the reader could not match confidently. It excludes these entries from the correction estimate. It does not list the entire backlog of unresolved corrections.

The text scan can miss a repair recorded only in source code, a differently worded note or a declaration with a common name. It can also misinterpret a note. Reviewers still need to check the exact claim, hypotheses, build and remaining clauses. The reader never approves a correction or an omission.

The reader uses public, read-only requests to GitHub. On later revisions it reads the survey ledger and the selected commit's file tree. It fetches the inventory and individual Lean files only for potential new matches. If evidence retrieval fails, the correction estimate becomes unavailable while the ledger counts and resolution bound still update. The next refresh retries. Use **Refresh** to recheck evidence on the same revision.

## Maintaining the reader

The site runs directly from `docs/`. For GitHub Pages, select **Deploy from a branch**, **main** and **/docs** in the repository's Pages settings. Keep the organization profile's web link aligned with the published site URL.

To change the reader, edit the HTML, CSS or JavaScript here and rebuild the download from the repository root. The ZIP contains the same reader with its assets inlined and the license. The archive includes pinned links to Lean examples and candidate corrections. It fetches the ledger at runtime.

```sh
python3 scripts/pack_htt_progress.py
python3 scripts/pack_htt_progress.py --check
node --test scripts/test_htt_progress.cjs
CHECK_HTT_HUB=1 node --test scripts/test_htt_progress.cjs
```

The last command also checks the current public Hub report against its selected ledger. Updates to the ledger alone require no rebuild.
