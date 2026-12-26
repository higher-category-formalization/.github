# HTT source candidate · 26 December 2026

This candidate freezes the code and public records behind **1,521 of 1,730 numbered HTT entries (87.9%)**. It is ready for source review. A release decision is still pending.

[Source record](sources.json) · [Restore script](../../../scripts/source_candidate.py) · [Publication checklist](../RELEASE.md#proposed-publication-checklist)

## What this covers

| Record | Evidence and limits |
| --- | --- |
| [Hub eabebfe](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/tree/eabebfebe5e68bef1327ec5acece952abea1c391) | The six mounted commits give the project context. This check does not build the other formalizations. |
| [Book 49aa156](https://github.com/higher-category-formalization/higher-topos-theory/blob/49aa15618acb953ee3f1f2df92f300e5260f7d8f/docs/ledger.csv) | 1,461 proved and 60 reused. The 55 refuted and 154 planned items remain in the denominator. A numbered item may be a definition, example or remark. |
| [Book dependencies](https://github.com/higher-category-formalization/higher-topos-theory/blob/49aa15618acb953ee3f1f2df92f300e5260f7d8f/lake-manifest.json) | Lean 4.36.0 and ten Git dependencies. The Hub mounts the shared library at `cb938d4`. The Book uses `add9228`. The restore keeps both copies. |
| [Public profile 7a0e711](https://github.com/higher-category-formalization/.github/blob/7a0e71110be68b4331acb6ab28f611aa977341dc/profile/FINDINGS.md) | The frozen guides record human readings of 34 of 152 HTT reports. These were selected reports. The separate [audit samples](https://github.com/higher-category-formalization/.github/blob/7a0e71110be68b4331acb6ab28f611aa977341dc/profile/audit/README.md) have no new decisions. External issue discussions can change. |

### Evidence to review

- **Existing build.** The [integration report](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/4117#issuecomment-8082119689) records a successful incremental build with warnings treated as errors and a separate axiom audit on [e558688](https://github.com/higher-category-formalization/higher-topos-theory/commit/e558688541807349cf5d9ebdd004b109f829ab6d). The verifier compares the reported commit and the merged Book commit with the recorded Git tree. A fresh clean build of the candidate remains open.
- **Known discrepancy.** The [headline check](https://github.com/higher-category-formalization/higher-topos-theory/blob/49aa15618acb953ee3f1f2df92f300e5260f7d8f/tools/check_ledger_drift.py#L54-L81) exits with one finding. [Definition 7.3.4.2](https://github.com/higher-category-formalization/higher-topos-theory/blob/49aa15618acb953ee3f1f2df92f300e5260f7d8f/HigherToposTheory/Chapter7/LeftExactLocalizationFilteredColimits.lean#L313-L319) exists in Lean. The [ledger](https://github.com/higher-category-formalization/higher-topos-theory/blob/49aa15618acb953ee3f1f2df92f300e5260f7d8f/docs/ledger.csv?plain=1#L1477) leaves a comparison at arbitrary ambient universes open. This entry contributes zero to coverage.
- **Still open.** Record a clean build and axiom audit for this candidate, compare the headline statements with the cited edition, document outstanding disagreements and obtain maintainer approval before announcing a release.

## Restore and verify

Use Git and Python 3.10+ from a reviewed checkout of this profile repository. Keep the script and record from the same revision. Pick a new directory outside the checkout. The first command downloads source repositories from GitHub. The second repeats the checks offline.

```sh
python3 scripts/source_candidate.py --fetch ../hcf-2026-12-26
python3 scripts/source_candidate.py ../hcf-2026-12-26
```

The first command refuses to overwrite an existing directory. If a download fails, use another new directory for the retry. The verifier checks the exact commits, working tree status, Hub mounts, Lake sources and revisions, four Book input digests, toolchain declaration, coverage counts and the Git tree cited in the build report. It does not run downloaded project code. Ignored build products, external URLs and the mathematical content of the reports are outside the check.

The frozen profile is in `profile/` inside the new directory. The Book is in `hub/external/higher-topos-theory/`. Each repository is a shallow detached checkout. Fetch further history separately if needed. For a clean build, use a fresh restore with the [Book build instructions](https://github.com/higher-category-formalization/higher-topos-theory/blob/49aa15618acb953ee3f1f2df92f300e5260f7d8f/README.md#build-and-verify) and record the command output for the exact revision.

## Updating the record

This is a fixed record. A new candidate needs its own dated record and evidence. The `snapshot` field preserves the output of the [citation exporter proposed in Hub #4106](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/c93f3f875fc4479f112bd32972a522dd737e017c/scripts/citation_snapshot.py) at the selected Hub commit. The exporter is only needed to prepare another record.

Use `format` 1, the exact public profile commit in `profile` and the exported JSON object in `snapshot`. Include `book_evidence` only when a report identifies the tested commit and source tree. Use `--record PATH` to test a new record. Keep the scope and permissions of the [source repositories](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/eabebfebe5e68bef1327ec5acece952abea1c391/okf/org/licensing-and-citation.md) with any redistribution. No tag, DOI or release is created by these commands.
