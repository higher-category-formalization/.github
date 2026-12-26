# Interactive HTT progress

**[Open the interactive table](https://higher-category-formalization.github.io/.github/)** in your browser.

For a local copy, [download the reader (ZIP)](https://github.com/higher-category-formalization/.github/raw/refs/heads/main/docs/HTT-Progress.zip), extract it and open `HTT-Progress.html` in a current browser with an internet connection. You can keep the same file as the book progresses.

Choose a chapter or filter by entry type, status or change since [24 December 2026](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc5b14c375e2f96467bddb248483541777a63b6f/docs/ledger.csv). Search by reference prefix, Lean declaration or note. Expand a row for the evidence and links to both ledger revisions.

The reader follows the [Hub report](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/generated/progress.md#higher-topos-theory-in-lean). When the Hub selects a new HTT revision, the reader fetches its ledger and checks the total, proved, reused, refuted and covered counts before updating. It checks on open, every ten minutes while visible and on return to an overdue tab. GitHub may cache the report for several minutes. A failed check leaves the last displayed revision on screen with a warning.

Only proved and reused entries count toward coverage. The [audit dashboard](https://github.com/higher-category-formalization/.github/blob/main/profile/audit/README.md) tracks reviews of the mathematical statements separately.

## Maintaining the reader

The site runs directly from `docs/`. For GitHub Pages, select **Deploy from a branch**, **main** and **/docs** in the repository's Pages settings. Keep the organization profile's web link aligned with the published site URL.

To change the reader, edit the HTML, CSS or JavaScript here and rebuild the download from the repository root. The ZIP contains the same reader with its assets inlined and the license. No ledger data, accounts or secrets are bundled.

```sh
python3 scripts/pack_htt_progress.py
python3 scripts/pack_htt_progress.py --check
node --test scripts/test_htt_progress.cjs
CHECK_HTT_HUB=1 node --test scripts/test_htt_progress.cjs
```

The last command also checks the current public Hub report against its selected ledger. Updates to the ledger alone require no rebuild.
