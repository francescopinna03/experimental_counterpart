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
base=44a9e11
[ "$(git rev-parse --short=7 HEAD)" = "$base" ] || { echo "HEAD is not $base, nothing was touched, stopping"; exit 1; }
for f in documents/Same_Choices_Paper.tex dossier/Protocol_dynamic_identification.md dossier/Analysis_plan.md; do
  grep -q "Manghi, Coricelli, Di Cagno and Taurino (2026)" "$f" || { echo "$f does not contain the updated reference, nothing was touched, stopping"; exit 1; }
done
grep -q "^## Update of December 12, 2026" dossier/Revision_log.md || { echo "the revision log does not contain the new entry, nothing was touched, stopping"; exit 1; }
allowed='^(scripts/commit_series\.sh|documents/Same_Choices_Paper\.(tex|pdf)|dossier/(Protocol_dynamic_identification|Analysis_plan|Revision_log)\.md)$'
unexpected=$(git status --porcelain --untracked-files=all | cut -c4- | sed 's/.* -> //' | grep -Ev "$allowed" || true)
if [ -n "$unexpected" ]; then echo "unexpected changes, nothing was touched, stopping:"; echo "$unexpected"; exit 1; fi
before=$(git rev-list --count HEAD)
step "Paper and protocol with the updated reference" "Paper, protocol, analysis plan, revision log and commit helper." documents/Same_Choices_Paper.tex documents/Same_Choices_Paper.pdf dossier/Protocol_dynamic_identification.md dossier/Analysis_plan.md dossier/Revision_log.md scripts/commit_series.sh
after=$(git rev-list --count HEAD)
git log --show-signature -"$((after-before))" --format='%h %G? %s' 2>/dev/null | cat
if [ -n "$(git status --porcelain)" ]; then echo "working tree not clean after the series:"; git status --short; exit 1; fi
echo "series complete, $((after-before)) commit, working tree clean"
