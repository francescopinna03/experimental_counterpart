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
for f in documents/Same_Choices_Paper.pdf documents/Same_Choices_Paper.tex dossier/design_data/replications_H1_full_A.csv dossier/design_data/replications_H1_compact_N.csv dossier/figures/simulation_full.png dossier/figures/simulation_compact.png; do
  [ -f "$f" ] || { echo "missing $f, stopping"; exit 1; }
done
allowed='^(README\.md|scripts/commit_series\.sh|slides/full_simulation\.png|documents/Same_Choices_(Paper|Design)\.(tex|pdf)|dossier/(Protocol_dynamic_identification|Analysis_plan|Revision_log|README)\.md|dossier/full_simulation\.py|dossier/figures/(full_simulation|simulation_(full|compact))\.png|dossier/design_data/(replications|simulation)_H1_(full|compact)_[A-HJ-N]\.csv|dossier/design_data/(calibrated_H1|criteria|simulation_H2|bootstrap_H1|departures_H1)_(full|compact)\.csv|dossier/design_data/simulation_pilot_(full|compact)\.json|dossier/design_data/(bootstrap_H1_example|calibrated_H1|criteria_12_3|simulation_H1|simulation_H1_[0-4]|simulation_H2|simulation_pilot)\.csv|dossier/design_data/simulation_pilot_summary\.json|dossier/design_data/replications_H1_(contraction|null)_[a-z0-9_]+\.csv)$'
unexpected=$(git status --porcelain --untracked-files=all | cut -c4- | sed 's/.* -> //' | grep -Ev "$allowed" || true)
if [ -n "$unexpected" ]; then echo "unexpected changes, nothing was touched, stopping:"; echo "$unexpected"; exit 1; fi
before=$(git rev-list --count HEAD)
step "Simulation program for the present design" "Estimation with the pull and the rule weight, scenarios for the two variants of the design and calibration rules." dossier/full_simulation.py
git rm -f -q --ignore-unmatch dossier/design_data/bootstrap_H1_example.csv dossier/design_data/calibrated_H1.csv dossier/design_data/criteria_12_3.csv dossier/design_data/simulation_H1.csv dossier/design_data/simulation_H1_0.csv dossier/design_data/simulation_H1_1.csv dossier/design_data/simulation_H1_2.csv dossier/design_data/simulation_H1_3.csv dossier/design_data/simulation_H1_4.csv dossier/design_data/simulation_H2.csv dossier/design_data/simulation_pilot.csv dossier/design_data/simulation_pilot_summary.json dossier/design_data/replications_H1_contraction_0_15_anchoring_0_10.csv dossier/design_data/replications_H1_contraction_0_15_error_6.csv dossier/design_data/replications_H1_contraction_0_25_anchoring_0_10.csv dossier/design_data/replications_H1_null_anchoring_0_10.csv dossier/design_data/replications_H1_null_no_anchoring.csv
if [ -f dossier/figures/full_simulation.png ]; then git mv -f dossier/figures/full_simulation.png slides/full_simulation.png; fi
step "Outputs of the certifying simulation" "Replications, summaries, calibrations, criteria and figures for the two variants of the design." dossier/design_data dossier/figures slides
step "Protocol and extracts with the simulation of the present design" "Protocol, analysis plan, revision log and description of the package." dossier
step "Paper and design document" "Paper with the simulations and the appendices, and design document aligned with them." documents
step "README and commit script" "Repository description and commit helper." README.md scripts
after=$(git rev-list --count HEAD)
git log --show-signature -"$((after-before))" --format='%h %G? %s' 2>/dev/null | cat
if [ -n "$(git status --porcelain)" ]; then echo "working tree not clean after the series:"; git status --short; exit 1; fi
echo "series complete, $((after-before)) commits, working tree clean"
