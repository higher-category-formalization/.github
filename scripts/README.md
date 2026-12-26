# Findings index

Edit the [combined guide](../profile/finding/README.md) once. GitHub Actions regenerates the [English](../profile/FINDINGS.md) and [Japanese](../profile/FINDINGS.ja.md) overviews, the nine linked pages and the [issue index](../profile/FINDINGS-ISSUES.md) after a guide or generator change on main, daily at 00:17 UTC, and on manual dispatch. It publishes only the generated files listed in the workflow. A concurrent main update rejects the push safely. Rerun the job to regenerate on the new head.

The generator searches public issues across the organization for the source:erratum label and title phrases in TOPICS. It includes open and closed reports, deduplicated by repository and issue number. Correct titles or labels on the underlying issues. Manual edits to generated pages will be overwritten.

## Pages by source

The combined guide owns the report text, editions, evidence and credit. Each row belongs to one page. Books have their own pages, papers share one, and each implementation section has its own. Both overviews count the same guide entries and link to the original English reports. The separate issue index includes automatic search results. A title explicitly identifying a book can also appear in a collapsed list at the end of its guide. A search match alone never creates a check or increases the report count.

Keep the existing heading and table structure when adding rows. To give a new book its own page, register its exact heading in `BOOKS` and its label in `SOURCES`. For implementation sections use `CODE` and `IMPLEMENTATIONS` and add the Japanese label in `overview`. Add the new output path to the [workflow](../.github/workflows/findings.yml), check both overviews and run the tests. Regeneration uses the full guide, including issues outside the automatic search. Frozen audit inputs and the PDF are separate.

## Recording a check

Edit the [reading guide](../profile/finding/README.md). Cite printed pages as `IAS p. 65` or `IAS pp. 86–87` after a line break in the Passage cell. Keep other editions on separate lines. Include the issue and a concise report.

The last two cells are **Checks** and **Checked by**. Start both with `—`. Replace the first dash with links to public evidence, separated by `<br>`. Use only the checks documented for that report.

- `[Machine](https://…)` links to the exact checked example, proof or counterexample. State any scope limits in Report.
- `[Independent](https://…)` links to an independent reproduction or review with a recorded scope. A separate agent can qualify.
- `[Human · supported](https://…)` requires a person's source comparison with a specific passage and edition. Use `partial` for a narrower correction, `disputed` for a rejected diagnosis or `inconclusive` when the evidence does not settle it. Retain competing views in the linked discussion and record one current outcome per report. Revisit the evidence if the claim changes.

Credit a human source reviewer in **Checked by** only with permission for the specific attribution. Leave the dash in place when credit is absent. Never infer checks or attribution from issue closure, the reporter, a merge, a label or a passing build.

The HTT counts cover the entire reading guide, including entries outside the automatic search. They measure documented review coverage. They do not estimate the precision of AI reports or the correctness of the Lean library.

## Sampling HTT reports

For a separate audit, freeze the guide at a commit, define eligibility before reading outcomes and publish the selected IDs before review. To sample all HTT reports, include previously checked entries. For AI-specific precision, establish provenance first and limit the population to documented AI reports. Use a seed fixed independently of the outcomes. The following example draws 20 unique reports from the HTT guide using a reproducible random ordering.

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

Run from the repository root with Python 3.10+ and authenticated GitHub CLI.

    python3 -m unittest discover -s scripts
    python3 scripts/findings.py
    git diff -- profile/FINDINGS.md profile/FINDINGS.ja.md profile/FINDINGS-ISSUES.md profile/finding

Empty, partial or truncated search results abort publication. No AI service, reviewer assignment or PR permission is required.
