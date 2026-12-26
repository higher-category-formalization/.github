#!/usr/bin/env bash
# Publish one generated Markdown file without checking out or running report data.
set -euo pipefail
case "$1" in
  synthetic) branch=hcf-live-synthetic ;;
  books) branch=hcf-live-books ;;
  queues) branch=hcf-live-queues ;;
  reliability) branch=hcf-live-reliability ;;
  *) echo 'Unknown report' >&2; exit 1 ;;
esac
ref="refs/heads/$branch"
test -s report.md
test "$(wc -c < report.md)" -lt 500000
parent=()
current=$(git ls-remote --refs origin "$ref")
if [ -n "$current" ]; then
  git fetch --quiet --no-tags --depth=1 origin "$ref"
  head=$(git rev-parse FETCH_HEAD)
  test "$head" = "${current%%[[:space:]]*}"
  test "$(git ls-tree --name-only "$head")" = README.md
  parent=(-p "$head")
fi
blob=$(git hash-object -w report.md)
tree=$(printf '100644 blob %s\tREADME.md\n' "$blob" | git mktree)
if [ -n "$current" ] && [ "$(git rev-parse "$head^{tree}")" = "$tree" ]; then
  echo "No report changes."
  exit 0
fi
commit=$(git -c user.name='github-actions[bot]' \
  -c user.email='41898282+github-actions[bot]@users.noreply.github.com' \
  commit-tree "$tree" "${parent[@]}" -m "Refresh HCF $1 report")
git push origin "$commit:$ref"
