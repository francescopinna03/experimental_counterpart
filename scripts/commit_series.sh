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
for f in documents/Same_Choices_Paper.pdf documents/Same_Choices_Paper.tex documents/Same_Choices_Design.pdf dossier/design_data/checks.json dossier/design_data/departures_H1_full.csv dossier/design_data/departures_H1_compact.csv dossier/design_data/replications_H1_full_P.csv dossier/design_data/replications_H1_full_Q.csv dossier/design_data/replications_H1_compact_P.csv dossier/design_data/replications_H1_compact_Q.csv dossier/design_data/simulation_H1_full_P.csv dossier/design_data/simulation_H1_full_Q.csv dossier/design_data/simulation_H1_compact_P.csv dossier/design_data/simulation_H1_compact_Q.csv; do
  [ -f "$f" ] || { echo "missing $f, stopping"; exit 1; }
done
allowed='^(README\.md|scripts/commit_series\.sh|documents/Same_Choices_(Paper|Design)\.(tex|pdf)|dossier/(Protocol_dynamic_identification|Analysis_plan|Revision_log)\.md|dossier/(full_simulation|design_checks)\.py|dossier/design_data/(replications|simulation)_H1_(full|compact)_[PQ]\.csv|dossier/design_data/departures_H1_(full|compact)\.csv|dossier/design_data/checks\.json)$'
unexpected=$(git status --porcelain --untracked-files=all | cut -c4- | sed 's/.* -> //' | grep -Ev "$allowed" || true)
if [ -n "$unexpected" ]; then echo "unexpected changes, nothing was touched, stopping:"; echo "$unexpected"; exit 1; fi
before=$(git rev-list --count HEAD)
step "Simulation scenarios with two error scales and design checks" "Two further scenarios of the simulation program and two further values of the design checks." dossier/full_simulation.py dossier/design_checks.py
step "Outputs of the added scenarios and checks" "Replications, summaries and departures for the two variants of the design, and the collected checks." dossier/design_data
step "Protocol and extracts with the added analyses" "Protocol, analysis plan and revision log." dossier
step "Paper and design document" "Paper with the added literature, analyses and scenarios, and design document aligned with them." documents
step "README and commit script" "Repository description and commit helper." README.md scripts
after=$(git rev-list --count HEAD)
git log --show-signature -"$((after-before))" --format='%h %G? %s' 2>/dev/null | cat
if [ -n "$(git status --porcelain)" ]; then echo "working tree not clean after the series:"; git status --short; exit 1; fi
echo "series complete, $((after-before)) commits, working tree clean"
