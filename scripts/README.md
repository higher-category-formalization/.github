# Findings index

GitHub Actions rebuilds the [overview](../profile/FINDINGS.md), reading guides and [issue index](../profile/FINDINGS-ISSUES.md) every six hours (00:17, 06:17, 12:17 and 18:17 UTC), on manual dispatch and after the editorial guide, generator or workflow changes on main. New issues in other repositories appear on the next refresh. The PR job runs offline tests with read-only access. Only the main job can publish the named outputs.

## Reporting a finding

Use the Hub’s [source error convention](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/automation/workflows/parallel-workflow.md) and the `source:erratum` label. Name a single work and passage. Existing reports can use their usual prose. For example, an issue about a missing hypothesis can use these fields.

```text
[Source erratum] Cisinski 7.5.21: pullback invariance

Reference: Cisinski, Higher Categories and Homotopical Algebra, Corollary 7.5.21.
Printed pages: 381–382
Summary: The proof invokes 7.5.20, which also requires the lower-right object to be fibrant.
```

- Public issues across the organization enter the search by label or title. A title-only match can enter a guide when a member, owner or collaborator explicitly tags a source erratum, correction, scope note or clarification. Lane assignments, dismissed issues and known transcript-only discrepancies do not become automatic reports.
- The generator identifies Higher Algebra (HA), HTT, Riehl–Verity (RV), Cisinski’s single-author book and *Synthetic Category Theory* (CCW) from titles and source citations. A versioned arXiv citation, passage and page can identify a paper. For an implementation report, name the implementation in the title and give a `Code:` or `Declaration:` field.
- It selects a short excerpt from the summary, cited discrepancy, problem or repair. Older reports can use a diagnostic sentence or a descriptive subtitle. This is an extractive summary. Open the linked issue for context and later discussion.
- Printed page spans in the report take priority. A proof can continue beyond its numbered heading. When pages are absent, an exact reference can supply a starting page marked **(ledger)** from the pinned [HTT](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc43403cd19af649d796949ebb1c4121d042bc77/docs/ledger.csv), [RV](https://github.com/higher-category-formalization/lean-formalizations/blob/b3ce2f5e177cf91870e5e2e3dcb36b79bd2d4a51/docs/ledgers/rv.csv) or [Cisinski](https://github.com/higher-category-formalization/lean-formalizations/blob/b3ce2f5e177cf91870e5e2e3dcb36b79bd2d4a51/docs/ledgers/cisinski.csv) ledger. The generator reads only the printed page column. It never downloads a PDF or follows an issue-supplied URL. Give explicit printed pages for HA, CCW and other editions.
- An automatic row appears in the relevant guide and the report count, marked *Auto*. The checks and public credit stay blank. Ambiguous or incomplete issues remain in the [issue index](../profile/FINDINGS-ISSUES.md). When a single destination is known, they also appear collapsed at the end of that guide. Correct the source issue to retry on the next refresh.

## Implementation findings

Use the `finding` label or have a member, owner or collaborator open a public issue beginning with `[Finding]`. Include an exact declaration or file and a short description of the failure. For example,

```text
[Finding] Lean–Rzk bridge comparison
Implementation: Lean–Rzk bridge
Declaration: Example.compare
Finding: The comparison requires an extra choice of lift for each boundary.
```

Use `Lean HTT`, `Lean shared`, `Rzk`, `mRsk` or `Lean–Rzk bridge`. An explicit implementation distinguishes a limitation in code from an erratum in a book it cites. For a generic title the Book, Shared and two Rzk library repositories supply defaults. In the Hub or rzk-lean-core name the component. Scope and review credit remain editorial. For Higher Algebra use the title, exact numbered passage and printed page to join its existing section in Papers.

## Editing a report

The [editorial guide](../profile/finding/README.md) takes precedence by repository and issue number. Adding a row there replaces the automatic version and keeps the count at one. Subsequent edits to the issue update only its search listing. An automatic row can change or disappear when the underlying issue changes. Preserve a reviewed correction in the editorial guide. Direct edits to generated pages will be overwritten.

Each book page groups reports by chapter or appendix, then by section. For example, 4.3.8 goes under **Chapter 4 → Section 4.3** and A.2.vi goes under **Appendix A → Section A.2**. Use the same two levels under the book title in the editorial guide. A section heading takes precedence over the first passage cited in a row. Automatic rows use the cited reference and share the table with any editorial reports in that section. Numbered statements follow the order in the book, with ties in editorial order. Roman-numbered exercises follow those statements.

### Chapter and section titles

The [HA catalog of headings](../data/books/ha.json) supplies chapter and section titles for Higher Algebra. [book_titles.json](book_titles.json) supplies the other four books, including sections without reports. A refresh looks up the work, number and cited edition locally. It creates a heading when the first report arrives, preserves links such as `#section-41` and leaves empty sections out of the page. If the section is missing from the cited table of contents, the automatic report stays in the issue index until the reference or catalog is corrected.

| Work | Reference edition | Source for headings |
| --- | --- | --- |
| Higher Algebra | 2017-09-18 | [Author PDF](https://www.math.ias.edu/~lurie/papers/HA.pdf) · [Book record](../data/books/ha.json) |
| Higher Topos Theory | 2017-04-09 | IAS, pp. v–vi, [book record](https://github.com/higher-category-formalization/higher-topos-theory/blob/bc43403cd19af649d796949ebb1c4121d042bc77/README.md) |
| Elements of ∞-Category Theory | 2025-06-05 | pp. v–vii, [edition record](https://github.com/higher-category-formalization/lean-formalizations/blob/b3ce2f5e177cf91870e5e2e3dcb36b79bd2d4a51/docs/ledgers/README.md#baseline-and-source-verification) |
| Higher Categories and Homotopical Algebra | 2026-07-30 | pp. v–vi, [edition record](https://github.com/higher-category-formalization/lean-formalizations/blob/b3ce2f5e177cf91870e5e2e3dcb36b79bd2d4a51/docs/ledgers/README.md#baseline-and-source-verification) |
| Synthetic Category Theory, Vol. I | 2026-12-10 | pp. vi–x, [both editions cited in #1535](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/1535) |

Use the printed contents, including the original language and mathematical symbols. HTT gives its appendix no further title. Its items numbered 2.0.0.x, 3.0.0.x and 5.0.0.x appear under a dedicated **Chapter introduction** heading before the first section. This is a navigation label. The reference edition supplies the default titles. For another edition, record just the changes in `variants`, using `null` for an absent number. When two cited editions use different titles for one number, both appear with dates. Update the catalog and its coverage test together when a book changes.

Every table belongs to a category, even for a single report. Papers use the work as the heading. Implementation guides group reports by repository. An automatic implementation report filed on the Hub stays under **Hub reports** until an editorial entry supplies its target repository.

To add a book, register its heading in `BOOKS`, label in `SOURCES`, contents in `book_titles.json`, identification rules in `source_reports.py` and, if it uses a different numbering scheme, its section rules in `book_path`. For implementation sections use `CODE` and `IMPLEMENTATIONS`. Add the new output path to the [workflow](../.github/workflows/findings.yml), check the overview and run the tests. Frozen audit inputs and the PDF remain separate.

## Recording a check

Edit the [reading guide](../profile/finding/README.md). Cite printed pages as `IAS p. 65` or `IAS pp. 86–87` after a line break in the Passage cell. Keep other editions on separate lines. Include the issue and a concise report.

The last two cells are **Checks** and **Checked by**. Start both with `—`. Replace the first dash with links to public evidence, separated by `<br>`. Use only the checks documented for that report.

- `[Machine](https://…)` links to the exact checked example, proof or counterexample. State any scope limits in Report.
- `[Independent](https://…)` links to an independent reproduction or review with a recorded scope. A separate agent can qualify.
- `[Human · supported](https://…)` requires a person's source comparison with a specific passage and edition. Use `partial` for a narrower correction, `disputed` for a rejected diagnosis or `inconclusive` when the evidence does not settle it. Retain competing views in the linked discussion and record one current outcome per report. Revisit the evidence if the claim changes.

Credit a human source reviewer in **Checked by** only with permission for the specific attribution. Leave the dash in place when credit is absent. Never infer checks or attribution from issue closure, the reporter, a merge, a label or a passing build.

The HA and HTT report totals each include automatic and editorial rows. Human checks come exclusively from the editorial guide. They measure documented review coverage. They do not estimate the precision of AI reports or the correctness of the Lean library.

## Sampling HTT reports

For a separate audit, freeze the guide at a commit, define eligibility before reading outcomes and publish the selected IDs before review. To sample the editorial HTT reports, include previously checked entries. To cover the public guide as well, freeze the automatic rows separately. For AI-specific precision, establish provenance first and limit the population to documented AI reports. Use a seed fixed independently of the outcomes. The following example draws 20 unique reports from the editorial HTT guide using a reproducible random ordering.

    git rev-parse HEAD
    python3 - <<'PY'
    import hashlib, re
    from pathlib import Path
    seed = "example-only"
    guide = Path("profile/finding/README.md").read_text(encoding="utf-8")
    section = guide.split("— Higher Topos Theory\n", 1)[1].split("\n### ", 1)[0]
    urls = re.findall(r"^\| \[[^]]+\]\((https://github\.com/[^)]+/issues/\d+)\)", section, re.M)
    assert len(urls) == len(set(urls)) and len(urls) >= 20
    print(*sorted(urls, key=lambda url: hashlib.sha256((seed + "|" + url).encode()).digest())[:20], sep="\n")
    PY

Keep difficult or inconclusive cases in the sample. Report the population, sample size, outstanding checks and all outcomes. Count distinct reports once. Audit shared definitions and their downstream uses separately.

## Regeneration

Run from the repository root with Python 3.10+, curl and authenticated GitHub CLI.

    python3 -m unittest discover -s scripts
    python3 scripts/findings.py
    git diff -- profile/FINDINGS.md profile/FINDINGS-ISSUES.md profile/finding

Empty, partial or truncated searches and failed ledger downloads abort publication. No AI service, reviewer assignment or PR permission is required.

## Comparing Findings with the mounted Book

The [editorial check](https://github.com/higher-category-formalization/.github/actions/workflows/findings-checks.yml) runs every twelve hours and on manual dispatch. Open a run summary for suggested rechecks. Download the artifact for the detailed JSON and rebuilt PDF. These outputs never overwrite the published notes or award verification credit.

Run `python3 -B scripts/findings_sync.py` in a full profile checkout with an authenticated GitHub CLI, Git, pdfLaTeX and tikz-cd. The script fetches two exact Book commits as data in a temporary bare repository and writes to `report/`. It compares the two most recent Hub mounts and the current HTT guide with its previous version. The comparison windows are independent. It checks explicit Lean paths in notes, not transitive dependencies. A listed declaration can cover only a witness. Read the corresponding source and report before editing.

The TeX check compares Hub issue numbers across the reading guides with the selective mathematical notes. The rebuilt PDF is available in the artifact for optional inspection.

The same run checks present-tense PR descriptions against GitHub. It scans linked HCF PRs in the editorial source across all guides and references such as `Open Book PRs 12 and 13` in TeX, including line wraps. It reports merged and closed-without-merge references separately. A wording flag is a request to read the surrounding text. It does not verify mounting or detect arbitrary paraphrases.

When every PR after an explicit TeX status prefix has merged, the artifact includes a suggested `status.patch`. Inspect it on the exact profile revision, run `git apply --check status.patch` and apply only appropriate edits. Rebuild the PDF, compare the guide and submit the result for review. Mixed groups, free prose, attribution and changes to the mathematical claim always need a reader.
