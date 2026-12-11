# Experimental counterpart

Design materials for the experiment "Same Choices, Different Reasonings", a reservation-price design for selection neglect and elicitation effects. The experiment is the empirical counterpart of the companion preprint

Pinna, F. (2026). Dynamic Identification of Behavioral Reasoning in Finite Games. SSRN 7251718, revised version, November 2026. https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7251718

and it is anchored to that public version. The experiment is designed and documented for presentation within the course Experimental and Behavioural Economics at LUISS Guido Carli (Daniela Di Cagno and Irene Maria Buso). It has not been executed and no human data exist. This repository is provisional and will later become a section of the replication package of the preprint, https://github.com/francescopinna03/Dynamic_Identification.

## Layout

- `dossier/` the complete protocol (`Protocol_dynamic_identification.md`) and its extracts: analysis plan, participant instructions, comprehension quiz and script. It also holds the revision log, the layout files for the Word and PDF exports, and the programs with their outputs in `design_data/` and `figures/`. `dossier/README.md` describes the package.
- `documents/` the paper (`Same_Choices_Paper.tex`), which states the theory, the design, the hypotheses, the statistical model and the simulations and carries in its appendices the proofs, the relation to the preprint and the complete instructions for participants. The folder also holds the explanatory note on the experimental apparatus (`Same_Choices_Explanatory_Note.tex`), written for a reader of experimental economics and kept as written in November 2026, before the simulation of the present design, and the design document (`Same_Choices_Design.tex`), which starts from the theory of the preprint.
- `slides/` the first presentation deck (October 19, 2026) and the project update deck (November 4, 2026). They show the design as it stood at those dates, before the revision recorded in `dossier/Revision_log.md`, and the folder keeps the figure of the simulation of that earlier design, which the second deck displays.
- `scripts/` the signed commit series used to update the repository.

## Reproducing the numbers

```
python3 -m pip install -r requirements.txt
cd dossier
python3 design_checks.py
python3 partner_comparison_check.py
python3 make_facsimile.py
python3 full_simulation.py check
python3 full_simulation.py all - - full
python3 full_simulation.py all - - compact
```

`design_checks.py` reproduces the posterior enumeration, the benchmark prices under the averaging and the dampening rule, the identity of the pull, the counterexample of the attraction toward the center, the trial templates, the calendars and the analytic equivalence scenarios, and collects the numbers quoted in the protocol and in the explanatory note in `design_data/checks.json`. `partner_comparison_check.py` simulates the comparison between partners in the single-seller trials with and without its correction, with an optional replication count as argument, and takes a few minutes at the default of 1,000. `make_facsimile.py` draws the illustrative task screen.

`full_simulation.py` simulates the entire analysis procedure for the design with 22 purchase trials (`full`) and for the shorter variant of sixteen (`compact`). It estimates the interval-censored likelihood with individual effects, the pull and the rule weight, and it applies the test of the first hypothesis, the test of the averaging rule, the two comparisons that do not depend on the model, the equivalence test at each candidate sample size, the bootstrap over pairs on an example dataset, the pilot rule and the criteria of Section 12.3 of the protocol. The designs `full_converted` and `compact_converted`, in which the placebo and the revelation trials become single-seller trials, serve the rule of Section 12.3 and were not needed.

The syntax is `python3 full_simulation.py <part> [replications|-] [scenarios|-] [design]`. The parts are `check`, `h1`, `summary`, `boot`, `h2`, `figure`, `criteria` and `all`, a dash keeps the default, the scenarios are given as letters, and the design defaults to `full`. For instance `python3 full_simulation.py h1 - FG compact` runs scenarios F and G of the shorter variant with the default of 2,000 replications, and `summary` rebuilds the summary files from the saved replications. Each scenario writes its own file of replications, so an interrupted run resumes from the missing scenarios. On an eight-core laptop a scenario of the first hypothesis takes 13 to 41 minutes and the two variants about seven and a half hours, so a full run is best started in the background with its output sent to a log file. The number of worker processes defaults to the number of cores and can be set with the environment variable `PROCESSES`. Random seeds are fixed, and results do not depend on the number of processes. On a second platform the simulated data were identical and the estimates agreed to the third decimal place.

The simulation outputs in `dossier/design_data/` come from the certifying run completed on December 3, 2026, with 2,000 replications for each of nine scenarios in each variant, documented in Section 12.4 of the protocol and in Section 7 and Appendix C of the paper. The asymptotic likelihood-ratio test of the first hypothesis does not hold its level when individual degrees with a zero mean act through the dampening rule, so the critical value is calibrated under the less favorable of the two rules (`calibrated_H1_full.csv` and `calibrated_H1_compact.csv`). With the calibrated values every criterion of Section 12.3 of the protocol is met in both variants (`criteria_full.csv` and `criteria_compact.csv`), and the question on the form of the neglect is a preregistered hypothesis. Scenarios J to M and P and Q, outside the criteria, check the test of the first hypothesis under heavy-tailed errors, under lapses to the center of the list and under a smaller error in the lists with an announced value than in the purchase trials (`departures_H1_full.csv` and `departures_H1_compact.csv`).

## Citation

Pinna, F., and Sebastianelli, E. (2026). Same Choices, Different Reasonings: An Experimental Design for the Identification of Selection Neglect from Reservation Prices. Course project, LUISS Guido Carli. https://github.com/francescopinna03/experimental_counterpart
