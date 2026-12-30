# Rzk and proof transfer

[Hub evidence](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/generated/progress.md#rzk-verification-evidence) · [Checks and module lists](https://github.com/higher-category-formalization/.github/actions/workflows/synthetic-evidence.yml)

## Upstream Rzk checks

These are existing CI jobs for the exact source revisions selected by the Hub. Module counts come from the pinned manifests. They include dependencies where specified. They do not measure theorem coverage.

| Source revision | Configured checker | Manifest files | Typecheck | Changed source files |
| --- | --- | ---: | --- | ---: |
| [rzk-shott · 76c5b0c](https://github.com/higher-category-formalization/rzk-shott/tree/76c5b0cbd3e708e7d65eddeaaaee31a09c0332ae) | v0.11.4 | 33 | [Passed](https://github.com/higher-category-formalization/rzk-shott/actions/runs/48761740828/job/149903147210) | [22](https://github.com/higher-category-formalization/rzk-shott/compare/8c509958c68246af44bc82c2a6d132c4612bc57a...76c5b0cbd3e708e7d65eddeaaaee31a09c0332ae) |
| [rzk-formalizations · 086b01d](https://github.com/higher-category-formalization/rzk-formalizations/tree/086b01d72e67686d3f582d55c7b1e2ebf345595a) | v0.11.4 | 277 | [Passed](https://github.com/higher-category-formalization/rzk-formalizations/actions/runs/49209553110/job/151385793595) | [0](https://github.com/higher-category-formalization/rzk-formalizations/compare/b800e70ace8dfb753a9c5ecf14c6cc79ea17f2b7...086b01d72e67686d3f582d55c7b1e2ebf345595a) |

Formalizations includes 250 local files and 27 files from [upstream sHoTT f3176d9](https://github.com/rzk-lang/sHoTT/tree/f3176d918c293faa42efbdda729963aba05bbf7e). The organization fork above has its own revision.

## Lean core and bridge

[Core cabcb2e](https://github.com/higher-category-formalization/rzk-lean-core/tree/cabcb2e35f5c214d6c4ff442a9a455c26b51361d) · [3](https://github.com/higher-category-formalization/rzk-lean-core/compare/0b675077314d4994d9d48d533bccf31a18bb39af...cabcb2e35f5c214d6c4ff442a9a455c26b51361d) Lean files changed since [0b67507](https://github.com/higher-category-formalization/rzk-lean-core/tree/0b675077314d4994d9d48d533bccf31a18bb39af). File counts describe activity only.

| Component | Lean files | Changed, including removals |
| --- | ---: | ---: |
| [RzkCore](https://github.com/higher-category-formalization/rzk-lean-core/tree/cabcb2e35f5c214d6c4ff442a9a455c26b51361d/RzkCore) | 93 | 0 |
| [RzkSource](https://github.com/higher-category-formalization/rzk-lean-core/tree/cabcb2e35f5c214d6c4ff442a9a455c26b51361d/RzkSource) | 68 | 0 |
| [Bridge](https://github.com/higher-category-formalization/rzk-lean-core/tree/cabcb2e35f5c214d6c4ff442a9a455c26b51361d/Bridge) | 200 | 3 |
| [Semantics](https://github.com/higher-category-formalization/rzk-lean-core/tree/cabcb2e35f5c214d6c4ff442a9a455c26b51361d/Semantics) | 33 | 0 |
| [tests](https://github.com/higher-category-formalization/rzk-lean-core/tree/cabcb2e35f5c214d6c4ff442a9a455c26b51361d/tests) | 154 | 0 |

## Rezk completeness of S

Each stage concerns `S-is-rezk-II`. [Read the exact evidence and assumptions](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/blob/main/okf/generated/progress.md#rzk-verification-evidence). Unknown means a matching record is missing or its scope needs checking. The upstream typecheck alone cannot establish replay or model validity.

| Stage | Recorded result |
| --- | --- |
| RSTT diagnostic | Unknown |
| Lean replay | Unknown |
| Model and assumptions | Unknown |
| End to end | Unknown |
