# Human-Review Data (`data/`)

This directory stores **hand-curated, human-readable mathematical review and errata records** separately from the automated formalization ledgers (`docs/ledger.csv`, `okf/generated/progress.md`).

All files under `data/` are written in **English** and maintained directly by contributors—no LLM generation or automation pipeline is required to author or update an entry.

## Layout

```text
data/
├── README.md                  # Schema, editorial policy, and authoring guide
├── books/
│   ├── htt.json               # Higher Topos Theory metadata & table of contents
│   └── ha.json                # Higher Algebra metadata & table of contents
└── entries/
    ├── htt/
    │   └── <ref>.md           # e.g., 2.1.2.11.md, 6.5.1.15.md
    └── ha/
        └── <ref>.md           # e.g., 1.1.1.7.md, 1.1.3.3.md
```

### File naming

- Single numbered statement: `<ref>.md` (e.g., `6.5.1.15.md`, `1.1.1.7.md`).
- Multi-statement or unnumbered prose passage: `<prefix>-<short-slug>.md` (e.g., `2.4.4-before-2.md`, `1.2.3.27-28.md`), listing all covered numbered items in `refs`.
- Multiple independent errata on the same reference: `<ref>-<short-slug>.md`.

## Entry format

Each entry is a Markdown file with a minimal YAML frontmatter block for structured metadata (used to build the Review sidebar tree, header, link icon, info popover, search, and filters) followed by **freeform Markdown** with LaTeX math (`$...$` inline and `$$...$$` display).

### Frontmatter fields

| Field | Required | Type | Description |
| --- | :---: | --- | --- |
| `id` | Yes | string | Unique stable ID, e.g., `htt-6.5.1.15`, `ha-1.1.3.3` |
| `work` | Yes | string | Book key matching `data/books/<work>.json` (`htt`, `ha`) |
| `refs` | Yes | string[] | Numbered references covered by this entry, e.g., `["6.5.1.15"]` |
| `section` | Yes | string | Section or chapter key for sidebar grouping, e.g., `"6.5"`, `"1.1"`, `"A.2"` |
| `kind` | Yes | string | `Definition`, `Proposition`, `Lemma`, `Corollary`, `Theorem`, `Remark`, `Example`, `Notation`, or `Prose` |
| `title` | No | string | Optional short display label for the sidebar/list |
| `edition` | Yes | string | Fixed source edition date, e.g., `"2017-04-09"` (HTT IAS) or `"2017-09-18"` (HA author PDF) |
| `printed_pages` | Yes | string | Printed page or range, e.g., `"662"` or `"30–31"` |
| `pdf_pages` | No | string | PDF page or range when it differs from `printed_pages` |
| `source_url` | Yes | string | Public link to the exact cited edition/page |
| `hub_issue` | No | integer | Related GitHub issue number in `synthetic-and-analytic-higher-categories` |
| `category` | No | string[] or string | Free tags such as `typo`, `wrong-index`, `missing-hypothesis`, `false-claim`, `proof-gap`, `scope`, `ambiguity` |
| `severity` | No | string | `statement`, `proof`, or `notation` |
| `status` | No | string | `open`, `fixed-in-formalization`, `disputed`, or `resolved` |
| `human_review` | Yes | string | `pending`, `supported`, `partial`, `disputed`, or `inconclusive` |
| `reviewers` | No | string[] | Public GitHub handles (only with explicit permission for attribution) |
| `lean_links` | No | list | Optional references to Lean source files pinned to full 40-char commit SHAs (`label`, `repo`, `commit`, `path`, `lines`) |

### Body sections (freeform)

The Markdown body is intentionally **freeform** so each entry can use the structure that best explains the mathematics. Typical headings you may include in any order (and omit when unnecessary):

- `## Statement` or `## Source Excerpt` — exact verbatim excerpt of the disputed passage from the cited public edition
- `## Background` — mathematical context, definitions, or conventions needed to follow the discussion
- `## Issue` — what is missing, imprecise, or incorrect
- `## Counterexample` — explicit counterexample and verification
- `## Proposed Correction` — minimal corrected statement or proof fix
- `## Lean Evidence` — optional short fenced ```` ```lean ```` code block (no separate `snippets/` directory)
- `## Notes` — scope limits, related passages, discussion links, or editorial history

### Quotation & accuracy policy

- Quote the **exact verbatim wording** of the relevant passage(s) from the cited public edition, verified directly against the PDF—never paraphrase a disputed statement in a way that could alter its mathematical meaning.
- Keep each excerpt strictly scoped to what is needed to state and verify the erratum (do not reproduce full chapters or books).
- Always identify the exact edition, printed page, PDF page (if different), and public source URL.
- Never include private vault paths, internal machine paths, or unpublished source text.
- Preserve calligraphic/script letters, primes, indices, and diagram arrows faithfully using standard LaTeX (`\mathcal{C}`, `\mathcal{X}`, `f'`, `\Delta^1`, etc.).
- Write GitHub issue and PR references as explicit Markdown links (e.g., `[#355](https://github.com/higher-category-formalization/synthetic-and-analytic-higher-categories/issues/355)`, `[PR #20](https://github.com/higher-category-formalization/higher-algebra/pull/20)`); the viewer does not auto-link bare `#nnn`.

## Validation

Run the offline structural check from the repository root:

```sh
python scripts/check_data.py
```

The checker verifies JSON book catalogs, required frontmatter fields, unique IDs, enum values, commit SHA formatting, and valid work/section references without restricting the freeform Markdown body.
