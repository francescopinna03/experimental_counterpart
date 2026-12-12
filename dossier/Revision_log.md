# Revision log

## Version 2.0, October 9, 2026

Design planned, not executed. Version 2 replaces protocol 1.1. The confirmatory core is module X in prices. Depth and bridge remain exploratory.

| Proposal | Decision | Reason |
|:--|:--|:--|
| Certificates at 60% and 70% | Adopted | The audit confirms 3.40 discriminating trials against 1.05 in the old binary task |
| Removal of the scoring rule and the calculator | Adopted | The behavioral incentive problem documented by Danz and coauthors is relevant |
| Two prices to separate posterior and selection | Adopted with explicit assumptions | The conditional benchmark must be built from the posterior implied by the first price |
| Exact individual ratio from lists in steps of five | Corrected | Lists give intervals, and the error in the two prices makes the ratio nonlinear and biased |
| Price grid | Step one, formats 20-90 and 30-100 | Same length and common economic prices, different centers to test anchoring |
| Two intensities as a sufficient check | Scaled down | A 10% attraction toward 57.5 generates apparent contractions 0.1098 and 0.1072 |
| Calibration | Eight certain-value trials in addition to the sixteen urns | The urns do not check an error specific to the price instrument |
| Inactive slot paid through the final decision | Not adopted | With three equiprobable slots the final decision weighs 1, 2/3 and 1/3 in F, S and R |
| Inactive slot | Reserve at 50% | Equivalent to an always-available policy, and keeps the payment of the common decisions |
| No monetary risk | Binary prize kept | With direct monetary payments the reservation price would depend on risk preferences |
| 11-20 in the K core with two-step separation | Excluded from the core | Adjacent levels and a mixed equilibrium do not meet the constraint |
| K battery | Three selected games, six trials with role exchange | Maximin criterion on efficient information in an explicit benchmark |
| Equivalent-probability lists | Kept with a complementarity check | They are also sensitive to preferences over the source of uncertainty |
| Sixteen urns as an upper bound on noise | Claim removed | Precision does not transfer automatically across tasks |
| Variation identity as a test on raw prices | Corrected for the measurement model | With independent noise the spurious gap equals three error variances |
| Sample of 300 | Base conditional on the pilot criterion | 80% TOST power in the central scenario requires an SD of about 5.92 or less |
| χ recovered from the thresholds | Named effective contraction ψ | It equals χ in the static restriction, not automatically in the dynamic bridge |

The two primary hypotheses are the mean effective contraction in S and the average F-R equivalence of the observable final price within three points. The specification of H1 includes censoring and the measurement model.

## Update of October 15, 2026

The course experiment is anchored to the public version of the preprint, SSRN 7251718, August 8, 2026. The bibliographic entry of the protocol replaces the file reference with the SSRN citation and gives the exact anchors: Section 4.2 with Propositions 4.2 and 4.3 for the transformation of the joint law, Theorem 9.1 for the observation of processes, equation (77) and Section 13.1 for efficient information. The motivation declares the design an implementation of the measurements requested by Sections 10.3 and 12.4 and by the conclusions of the preprint, and distinguishes it from the three-game battery of Section 12. Working references in the text were replaced by complete citations. Numbers, tables and programs are unchanged.

## Update of October 28, 2026

Section 12.4 was added with the full simulation of the analysis procedure from the declared measurement model, the program full_simulation.py and the figure full_simulation.png. The table of Section 12.2 is qualified as an analytic calculation. The simulation program reached its final form, with error correlation between the lists, parallel execution and the criteria part, and the materials were published in the repository experimental_counterpart. Programs, data files and figures were renamed in English.

## Version 2.1, October 31, 2026

The certifying run of the simulation was completed, with 2,000 replications per scenario. The asymptotic likelihood-ratio test of H1 rejects a true null in 3.2 percent of replications, above the tolerance of Section 12.3, so the critical value is calibrated by simulation at 4.279, with a level of 2.25 percent on independent null replications and power of 99.45 percent at a contraction of 0.15. Every criterion of Section 12.3 is met with the calibrated value. Section 12.4 reports the run in full.

The primary test of H1 changes, before any data. The one-sided likelihood-ratio test with a critical value calibrated by parametric bootstrap under the null becomes primary, because its level is verified by simulation, while the level of the studentized dyad bootstrap is not and cannot be certified at reasonable cost with the current estimator. The dyad bootstrap is kept as a robustness check. Two rules are declared in advance in Section 10.1: if the goodness-of-fit check or the independent-placebo check rejects the measurement model, the dyad bootstrap becomes primary, and if the checks pass and the two procedures disagree, the calibrated test decides and both results are reported.

The dossier is translated into English. The extracts (analysis plan, instructions, quiz and script, presentation outline) are generated from the corresponding sections of the protocol, so that they cannot diverge from it.

## Update of November 23, 2026

The design is revised before any data. The purchase task becomes the whole experiment, and the dossier is rewritten on the present design.

| Proposal | Decision | Reason |
|:--|:--|:--|
| Exploratory module on reasoning about a partner, with three games, bets and computer trials | Removed | The confirmatory part never used it, and the session time goes to the purchase task |
| Two prices on the same screen as the only measure of the neglect | Six single-seller trials within pairs added, pull estimated as a common parameter | Joint trials identify only the composite of neglect and pull between the two prices |
| Two intensities of selection | Third intensity added, availability 0.95 and 0.05 | The averaging and the dampening rule part ways only under extreme selection |
| Averaging as the only description of the neglect | Rule weight connecting averaging and dampening, third hypothesis under a power rule | The form of the neglect is an empirical question, and the first test is exact only when the two rules coincide |
| Prize probability 0.5 plus points over 200 | 0.5 plus points over 140 | Steepest linear conversion that keeps the probability between zero and one in both formats |
| Flat incentives near the optimum left implicit | Declared, with practice lists with feedback and an individual understatement term | A threshold five points above the optimum costs about 2.4 euro cents in expectation |
| Drawing probabilities that included the removed module | 48, 13, 13, 16 and 10 percent | Shares of the remaining categories rescaled in proportion |
| Windows of 20 seconds | 30 seconds in the planning calendar, with a pilot rule that can raise them to 45 together with a variant of sixteen trials | A binding deadline could produce the neglect that the experiment measures |
| Equivalence margin of three points | Kept and declared as wide for a small neglect | A margin of two points would require an individual standard deviation of 3.9 or less |
| Comparison between partners as a check of the neglect without the model | Adopted as secondary, with a correction based on the two formats | Without the correction an attraction of 10 percent rejects a true null in 97 percent of samples |
| Role of the urns | Check of the premise of the prize rule and frequency of inattentive answers | With visible counts the choice is easy and does not bound the noise of the purchase task |
| Odd number of admitted participants | One participant drawn at random receives the fixed fee and does not take part | Pairs are formed after the quiz |
| Coefficient recovered from the thresholds named ψ | Written χ and called degree of selection neglect, with the caveat on the parameter of the preprint kept in Section 3 | One vocabulary across the protocol and the explanatory note |
| Outline of the oral presentation among the extracts | Removed | Presentation materials stay in the folder slides |

Section 6 now covers the pull and the two rules, Section 9.4 the incentives near the optimum, Section 10.3 the third hypothesis and Section 10.4 the secondary analyses. In the quiz the two questions on the removed module give way to one on a drawn price above the threshold and one on the independence of the availability from the threshold. The certifying simulation of Section 12.4 is kept and qualified as concerning the design with two intensities and joint trials only. Its numbers do not carry over, and the simulation of the present design is in preparation under the plan stated in that section.

The programs follow the text. design_checks.py covers the three intensities, the two rules, the identity of the pull, the calendars and the numbers quoted in the protocol, which are collected in checks.json. partner_comparison_check.py is new. select_K_battery.py and its outputs are removed. The explanatory note on the experimental apparatus is added to the folder documents, and the design document is rewritten on the present design.

## Update of December 3, 2026

The simulation of the present design is complete, before any data. Section 12.4 is rewritten on the certifying run, with 2,000 replications for each of nine scenarios in the design with 22 trials and in the shorter variant. The outputs of the run of October 31 on the design with two intensities leave the package and remain in the history of the repository, and its figure moves to the folder slides, next to the deck that displays it.

| Question left to the simulation | Outcome | Reason |
|:--|:--|:--|
| Critical value of the first test | Calibrated under the less favorable of the two rules, 5.757 with 22 trials and 5.593 in the shorter variant | When degrees with a zero mean act through the dampening rule the asymptotic test rejects a true null in 6.3 and 5.9 percent of replications |
| Conversion of the placebo and revelation trials into single-seller trials | Not needed | With the pull estimated, the power at a mean degree of 0.15 is at least 97.3 and 94.5 percent |
| Status of the third question | Preregistered hypothesis | The averaging rule is rejected in every replication in which the dampening rule generates the prices at a mean degree of 0.25 |
| Critical value of the corrected comparison between partners | Calibrated by simulation, 1.942 and 2.186 | In the shorter variant the normal value rejects a true null in up to 3.8 percent of replications |
| Sample of 300 | Kept as the planning base until the pilot | Both equivalence scenarios meet the criteria of Section 12.3 in both variants |

Four points of the plan are made explicit. The error scale is common to the two sellers in the main specification and differs between them in a sensitivity analysis (Section 10.1). The bootstrap samples of the primary test are generated under each of the two rules, and the larger of the two critical values is used (Section 10.1). The tolerance of 0.065 for the test at the 5 percent level, set in the program before the certifying run, is stated in Section 12.3. Scenario N, with a list error of six points, joins the eight scenarios announced on November 23. Four scenarios outside the criteria, J to M, examine heavy-tailed errors and lapses to the center of the list, and the test of the first hypothesis keeps its level and its estimate centered in all of them.

The program full_simulation.py is new. It estimates the model of Section 10.1 with the pull and the rule weight by adaptive Gauss-Hermite quadrature with an analytic gradient, writes one file of replications for each scenario and variant, and applies the calibration rules. After the certifying run two lines of its figure routine were changed, the position of the legend and a line break in an axis label, and the figures were drawn again from the saved replications. No number depends on that routine. The paper is added to the folder documents and the design document is aligned with the outcome of the simulation. The explanatory note is left as written in November, before this simulation.

## Update of December 11, 2026

The paper and the protocol take into account the evidence on the deliberate variation of repeated answers of Agranov and Ortoleva (2017) and of Manghi, Di Cagno and Coricelli (2025). The protocols differ in the number of paid requests that concern the same good, and Section 9.3 states why a prize paid as a probability gives no reason to vary the answers across them. Section 15 states what the design would observe if the reduction of compound lotteries failed.

| Point | Outcome | Reason |
|:--|:--|:--|
| Deliberate variation of the answers within a trial | Added to the threats of Section 5 | Under the reduction of compound lotteries every decision has a dominant answer, and the dispersion of the final prices shows the variation where the reduction fails |
| Dispersion of the final prices in F and R | Added to the secondary analyses of Sections 10.2 and 10.4 | A participant who varied her answers could leave the mean of her final prices unchanged |
| Correlation between the errors at the successive moments of a trial | Added to the exploratory analyses of Section 11 | Its sign separates an answer carried over from an answer deliberately varied |
| Smaller error in the lists with an announced value than in the purchase trials | Scenarios P and Q, outside the criteria, with 2,000 replications in each variant | The test of the first hypothesis rejects a true null in 1.1 and 1.0 percent of replications at the calibrated thresholds and its estimate stays centered |
| Buyer drawn to the higher value | Added to the check of Section 9.2 | The apparent degree stays below 0.01 and below 0.05, as for the risk-averse buyer |

The program full_simulation.py gains the two scenarios, with seeds of their own, and reproduces the earlier ones without any change. design_checks.py gains the two values of Section 9.2, and the entry of checks.json that holds them is renamed risk_attitudes_without_neglect. In the paper the final questions gain one for the participants of S and R on the influence of their earlier answers, the related literature gains Agranov, Caplin and Tergiman (2015), and the design document lists the dispersion of the final prices among the secondary analyses.

## Update of December 12, 2026

The reference to Manghi, Di Cagno and Coricelli (2025) is replaced throughout by the manuscript of October 2026 of the same work, Manghi, Coricelli, Di Cagno and Taurino (2026). Its results on dominance and on the conflict between the attributes of a lottery, on which Sections 9.2, 9.3, 10.1 and 15 rest, are unchanged. In the paper the related literature now reports that the distance between the expected utilities of the two lotteries does not account for the variation once dominance is taken into account, and the introduction counts the three departures from the assumptions on the errors and states the argument of Section 9.3.
