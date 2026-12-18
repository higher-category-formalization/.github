# Findings index

GitHub Actions regenerates all of [FINDINGS.md](../profile/FINDINGS.md) daily at 00:17 UTC and on manual dispatch from main. It commits only that file when the output changes. A concurrent main update rejects the push safely. Rerun the job to regenerate on the new head.

The generator searches public issues across the organization for the source:erratum label and title phrases in TOPICS. It includes open and closed reports, deduplicated by repository and issue number. Every report remains unverified. Correct titles or labels on the underlying issues. Manual edits to the page will be overwritten.

Run from the repository root with Python 3.10+ and authenticated GitHub CLI.

    python3 -m unittest discover -s scripts
    python3 scripts/findings.py
    git diff -- profile/FINDINGS.md

Empty, partial or truncated search results abort publication. No AI service, reviewer assignment or PR permission is required.
