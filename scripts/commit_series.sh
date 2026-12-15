#!/usr/bin/env bash
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"
verify() {
  git verify-commit HEAD >/dev/null 2>&1 || { echo "signature not verified on HEAD, stopping"; exit 1; }
  echo "verified: $(git log -1 --format='%h %s')"
}
step() {
  local title="$1"; local description="$2"; shift 2
  git add -A -- "$@"
  if git diff --cached --quiet; then echo "no changes for: $title"; return; fi
  git commit -S -m "$title" -m "$description" >/dev/null
  verify
}
base=81dc63b
[ "$(git rev-parse --short=7 HEAD)" = "$base" ] || { echo "HEAD is not $base, nothing was touched, stopping"; exit 1; }
paper=documents/Same_Choices_Paper.tex
if grep -q "This appendix" "$paper"; then echo "$paper still contains the earlier appendix openings, nothing was touched, stopping"; exit 1; fi
for opening in "together with two results, on the incentives of the price list" "Each participant's contribution to the likelihood of Section" "yields the tables that Section" "Every text that a participant receives is reproduced below"; do
  grep -qF -- "$opening" "$paper" || { echo "$paper does not contain the reworded appendix openings, nothing was touched, stopping"; exit 1; }
done
for f in documents/Same_Choices_Paper.tex documents/Same_Choices_Paper.pdf; do
  if git diff --quiet HEAD -- "$f"; then echo "$f is unchanged, nothing was touched, stopping"; exit 1; fi
done
allowed='^(scripts/commit_series\.sh|documents/Same_Choices_Paper\.(tex|pdf))$'
unexpected=$(git status --porcelain --untracked-files=all | cut -c4- | sed 's/.* -> //' | grep -Ev "$allowed" || true)
if [ -n "$unexpected" ]; then echo "unexpected changes, nothing was touched, stopping:"; echo "$unexpected"; exit 1; fi
before=$(git rev-list --count HEAD)
step "Paper with reworded appendix openings" "Paper and commit helper." documents/Same_Choices_Paper.tex documents/Same_Choices_Paper.pdf scripts/commit_series.sh
after=$(git rev-list --count HEAD)
git log --show-signature -"$((after-before))" --format='%h %G? %s' 2>/dev/null | cat
if [ -n "$(git status --porcelain)" ]; then echo "working tree not clean after the series:"; git status --short; exit 1; fi
echo "series complete, $((after-before)) commit, working tree clean"
