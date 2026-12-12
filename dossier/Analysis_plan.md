# 10 Hypotheses and preregistered analysis

## 10.1 First hypothesis

The first hypothesis is a positive mean degree of selection neglect in protocol S. It uses the first and only intermediate measurement foreseen in each trial, in the twelve joint trials and in the six single-seller trials together, so that the pull of Section 6.1 is estimated and removed. The prices of a list and the two persons of a pair are not aggregated as independent observations. The estimand is the cross-person mean of the coefficient $\chi_i$ in the static restriction of Section 4, with the rule weight of Section 6.2 at zero.

A noisy price is not divided directly by another noisy price to then compute a t test. The ratio is nonlinear and carries error in the variable used to build the benchmark. The primary plan uses an interval-censored likelihood, based jointly on the two thresholds. Calibration and grid effects enter the estimation and are re-estimated in every inferential replication.

The minimal specification is declared before the pilot. The logit of the subjective posterior is a combination of the logit of the prior and of the log likelihood ratios of the certificates already seen, with weights to be estimated and an individual intercept, as in the regressions of Grether (1980). A certificate not yet observed contributes zero. The two latent economic prices are $U=30+60\widetilde\pi$ and $S=C(\widetilde\pi)+\chi_iD(\widetilde\pi)$. In a joint trial the second moves toward the first by the pull, $S+\kappa(U-S)$, and in a single-seller trial it does not. The individual intercept and $\chi_i$ are jointly normal with free correlation.

The stated thresholds have mean $(1-z)P+zc-u_i$, where $P$ is the latent economic price, $c$ the center of the grid and $u_i$ the individual understatement of Section 9.4. A zero-mean bivariate normal error is added for the pair of lists, with a component common to the two lists of the same trial. The coefficient $z$ in the Bayesian problems is estimated from the grid randomization, and the one in the lists with an announced value is estimated separately. The error scale is common to the two sellers in the main specification, and the sensitivity analyses let it differ between them. The main specification transports the error component and the understatement of the lists with an announced value, while the sensitivity analyses vary their scale and allow an additional task-specific component. A smaller error in the lists with an announced value than in the purchase trials is the case to be expected. Every row of those lists has a dominant answer, the condition under which Agranov and Ortoleva (2017) and Manghi, Coricelli, Di Cagno and Taurino (2026) find almost no variation across repeated choices. A purchase at a price between the two values of the good joins a chance of gain to a chance of loss, a conflict of the kind to which the second paper relates the variation and which a participant who reasons in points would perceive. Agranov and Ortoleva (2025) find that on a price list most participants, when they are allowed to, mix the two options over a wide range of rows. Two scenarios of Section 12.4 simulate this case.

The contribution to the likelihood is the probability of the rectangle defined by the two observed intervals, integrated over the individual effects. In a single-seller trial the rectangle reduces to one interval. The test on the mean of $\chi_i$ is one-sided. The estimate of the coefficient is left free even outside the interval from zero to one. Such values are not truncated and are not interpreted as a valid cursed distribution. They serve to detect overreaction, inconsistency or inadequacy of the restriction.

The primary test is the one-sided likelihood-ratio test of a zero mean of $\chi_i$ against a positive mean. The hypothesis is supported when the estimated mean is positive and the likelihood-ratio statistic exceeds a critical value calibrated by parametric bootstrap under the null. Data are generated from the declared model at the restricted estimates of all nuisance parameters, with zero mean degree, and both models are re-estimated on each of 999 bootstrap samples. The critical value is the smallest value at which the share of samples with a positive estimate and a statistic above it does not exceed 0.025. Calibration parameters are re-estimated in every bootstrap sample and are not treated as known. The simulation of Section 12.4 motivates this choice. At this sample size the chi-square threshold holds its level when prices follow the averaging rule and rejects a true null in about 6 percent of samples when degrees with a zero mean act through the dampening rule, while the calibrated threshold has a verified level in both cases.

The studentized bootstrap over pairs, blocked by session, with 1,999 replications, is reported as a robustness check. A one-sided 97.5 percent lower bound above zero supports the hypothesis without relying on the parametric form of the measurement model. Two rules are declared in advance. First, the parametric calibration is valid only if the measurement model fits, and two checks decide this before the primary result is read: a goodness-of-fit test of the joint distribution of the observed interval pairs across trial cells, calibrated by 199 parametric bootstrap samples from the unrestricted fit, and the independent placebo, whose mean gap $U-S$ must be zero for any degree. If either check rejects at the 5 percent level, the bootstrap over pairs becomes the primary procedure. Second, if the checks pass and the two procedures disagree, the calibrated test decides and the disagreement is reported with both results.

The mandatory checks also include a model with different coefficients for the three intensities, sensitivity of the posterior to individual slopes and to more flexible specifications of the inputs, transport of error and attraction by factors 0.5, 1 and 2, and a logit kernel on complete purchase policies. The last one computes the value of each policy through the actual random draw of the row. It does not treat the rows filled by a single threshold as independent logits.

The test is run under the averaging rule. The plan declared that, if the simulation of Section 12.4 showed a failure of its level when neglect and overreaction cancel on average while prices follow the dampening rule, the critical value would be calibrated under the less favorable of the two rules. The simulation shows that failure, so this calibration applies. Bootstrap samples are generated under each of the two rules, at the estimates of the model with a zero mean degree in which the rule weight is fixed at zero for the first set and at one for the second, and the critical value is the larger of the two that result.

This procedure does not provide identification independent of the measurement model. If the sign depends on the specification of the posterior or on the transported error, the conclusion is that the neglect is not robustly separated from those alternatives. The algebraic ratio remains useful to explain the mechanism, but it does not replace this check.

## 10.2 Second hypothesis

The second hypothesis is the equivalence between F and R of the final price for the selective seller in the twelve joint trials, with a margin of three points. The margin concerns an observable outcome of the task, not a bound on every individual difference or on the parameter $\chi$.

To avoid imputing the latent price, the policy index on the common grid is defined as

$$P^{\mathrm{obs}}=30+\sum_{p=31}^{90}\mathbf{1}\{\text{purchase at price }p\}.$$

For a monotone list interior to the economic range, it equals the highest accepted price. It is defined also for policies that decline or accept all prices and uses exactly the same sixty decisions in the two formats. It deliberately discards information on answers outside the range 30 to 90, which is kept in the diagnostics and in the likelihood of H1.

For each person $P^{\mathrm{obs}}-C_{a,b}(\pi)$ is averaged over the twelve joint trials, using the objective final posterior for the adjustment. Subtracting the known benchmark removes part of the mechanical variation of the information histories without conditioning on a variable produced by the treatment. The effect of interest is the mean difference F minus R in this statistic, with equal weights for priors and intensities.

The main analysis compares the means of pairs with session fixed effects. The TOST uses alpha 0.025 on each side, so it requires the two-sided 95 percent interval to lie entirely within $[-3,3]$. Together with the level 0.025 of the first hypothesis, this choice conservatively controls the family of the two primary claims at 5 percent.

Three points are 5 percent of the distance between the values 30 and 90 and about a fifth of the gap between the benchmark prices averaged over the joint trials, 15.9 points. The margin is wide for a small neglect. A mean degree of 0.15 raises the same outcome by 2.4 points, less than the margin. With 100 persons per protocol a margin of two points would be sustained only if the individual standard deviation of the outcome did not exceed 3.9 points, in place of 5.9 (Section 12.2). The margin of three points is kept, and its adequacy is one of the points on which the judgment of an experimentalist is sought.

The result is average equivalence of the protocols in the task and under the incentives adopted. It is not proof that measuring is harmless in every condition. The three intensities, the two priors, the price for the always-available seller and the dispersion of the effects are shown separately. An interval that crosses the margin is inconclusive about equivalence, even if the difference from zero is not significant. A participant who varied her answers across the requests of a trial, in the sense of Section 9.3, could do so without moving the mean of her final prices. The same comparison is therefore reported among the secondary analyses for the standard deviation, across the joint trials of a person, of $P^{\mathrm{obs}}-C_{a,b}(\pi)$. A difference between F and R in this dispersion would show that the earlier requests change the final answers also where they leave their average unchanged.

## 10.3 Third hypothesis and the rule weight

The third hypothesis concerns the form of the neglect and is examined only if the first is rejected, since the form matters only when the neglect is present. It asks whether the share of the gap that buyers fail to cover stays the same when the selection becomes stronger or shrinks. In the statistical model the two rules of Section 6.2 are connected by the rule weight, common to all participants. The null hypothesis is a weight of zero, that is, the averaging rule, against the alternative that the dampening rule has positive weight. The test is a likelihood-ratio test at 5 percent with a critical value calibrated by simulation, on all the intensities.

Whether this question is a preregistered hypothesis or an estimate reported with its confidence interval is decided by a rule fixed in advance. It becomes a hypothesis only if the simulation shows a power of at least 80 percent to reject the averaging rule when the dampening rule is true and the mean degree is 0.25, the weight being estimated in either case. The simulation of Section 12.4 shows a power of 100 percent in the design with 22 trials and in the shorter variant, so the question is a preregistered hypothesis. The analysis with the rule weight is implemented in `full_simulation.py`. When the averaging rule is rejected, the mean degree estimated with a free weight is the estimate to be preferred.

## 10.4 Secondary analyses

The secondary analyses comprise the independence, revelation and announced-value placebos, order effects, the comparison of S with F and R, the dispersion of the final prices in F and R, the persistence of the coefficients between the first measurement and the final one, sensitivity to the grid center, and the urn choices. When the question of Section 10.3 is reported as an estimate, the rule weight joins this family. Estimates and intervals are reported, with a false discovery rate control separate and declared for this family. None of these results can retroactively replace a failed primary.

Two comparisons do not depend on the model. In the first, for each pair, the mean gap between partners in the single-seller trials is set against the mean gap within persons in the joint trials. A positive difference on average indicates that stating the prices together compresses them. The second bears on the neglect itself. In the single-seller trials the price that one partner states for the selective seller is set against the correct price at the belief revealed by the price that the other states for the always-available seller. Both prices are first corrected for the attraction measured by the two formats and for the understatement measured on the lists with an announced value. The correction subtracts from each price the attraction times the center of its list and the average understatement, and divides by one minus the attraction. The attraction is one tenth of the mean difference, net of the benchmark, between the prices of the two formats. A positive mean difference across pairs indicates neglect without the model of beliefs and of errors on which the likelihood rests.

The correction is necessary. In a preliminary simulation of 1,000 samples of 50 pairs, with an attraction of 10 percent and no neglect, the uncorrected comparison rejects at the 2.5 percent level in 97 percent of the samples. With the correction it rejects in 3 percent, and it detects a mean degree of 0.15 in 93 percent. The program is `partner_comparison_check.py` and its results are in `design_data/partner_comparison_check.csv`. The test compares the ratio between the statistic and its standard error, obtained from a bootstrap over pairs, with a critical value calibrated by simulation. The simulation of Section 12.4 confirms the figures above on the whole procedure and gives the critical value at the design parameters. The value used with the data comes from the same simulation repeated at the pilot estimates (Section 12.3).

The predictive comparison on the paths in R is kept as exploratory. Model E uses public information, T adds the last intermediate price pair, P adds both ordered pairs, and U uses the two pairs without time labels. All have access to the final public information. None receives a final price as a regressor to predict the final selective price of the same trial.

Validation is outside the training sample, with five groups of pairs and internal selection of hyperparameters. The score is the log probability of the observed interval or choice category. The gain per decision and its distribution by pair are reported. The threshold of interest of 0.01 nats remains an exploratory convention, without certified power.

## 10.5 Diagnostics before interpreting parameters

For every structural specification the report includes parameter recovery on simulated data, coverage of intervals, likelihood profiles, correlations between parameters, eigenvalues of the observed information and efficient information after the nuisance parameters. Final choices alone and additional measurements are compared keeping the same unit of observation and the same payoff normalization.

A numerically full rank is not enough. A direction with a very large standard error is weakly informative, and the rule weight and the pull are the first candidates. A precise estimate under a wrong measurement model does not resolve substantive identification.

# 11 Dynamics

The benchmark for the always-available seller is $B_t=30+60\pi_t$. Under the announced information structure it is a martingale. This makes the economic scale of the Bayesian revisions observable and allows comparing it with the revisions of the thresholds. Protocol R observes initial prices, prices after the first certificate and prices after the second.

The operational test compares the direction and size of the price revision with those of $B_t$. The order of the certificates is randomized. Inertia, over-revision and possible persistence of the initial deviation are analyzed, distinguishing them from the effect of the interface and from serial noise.

That the benchmark is a martingale does not imply that the collected prices are one. For example, if $Y_t=B_t+e_t$ with independent errors of variance $\sigma^2$, at a fixed prior and with two increments,

$$\mathbb E\!\left[(Y_1-Y_0)^2+(Y_2-Y_1)^2\right]=\operatorname{Var}(B_2)+4\sigma^2,$$

while $\operatorname{Var}(Y_2)=\operatorname{Var}(B_2)+\sigma^2$. Comparing the two quantities directly produces a gap of $3\sigma^2$ even when the benchmark is perfectly Bayesian. Heteroskedasticity, serial errors and censoring change the comparison further.

The test of the variation therefore uses the measurement model and is carried out within prior, avoiding mixing the initial variance of the priors 0.4 and 0.6 with the variance produced by the signals. It remains a martingale restriction, not an identification of the Bass lift. Moreover, the variation of the price of the good concerns a belief coordinate on the value, not directly the depth coordinate of the preprint.

A correlation between initial and final deviation is compatible with a stable trait, but also with attraction toward the center or serial error. The stability test reports these alternatives and does not automatically attribute persistence to the individual parameter alone. For this purpose the model is extended with a correlation between the errors of the lists of a seller at the successive moments of a trial, which the main specification sets to zero. Its sign is informative. It is positive when an answer, or the error behind it, is carried over to the next request, and negative when the answers of a trial are deliberately varied.

# 12 Sample and pilot rule

## 12.1 Numbers and organization

The design base comprises 300 persons in 150 pairs, 50 pairs per protocol. Ten main sessions of thirty persons have five F pairs, five S pairs and five R pairs. The pilot comprises 36 persons in two sessions of eighteen, with three pairs per protocol in each session. The pilot does not enter the main analysis. Pairs are formed after the quiz, so the realized numbers can fall short of the base (Section 13).

The main sample is sized on the aggregated person and on the randomized pair, not on the number of prices, clicks or trials. The claim that a continuous measure is worth two or three times a binary outcome is not used to justify N. The gain depends on the distribution, noise, censoring and the effect of interest.

## 12.2 Equivalence scenarios

The table assumes 100 persons per protocol, within-pair correlation 0.2, normal means of pairs and equal variances, without additional session effects. It uses the actual joint probability of passing both TOST tests, integrating the uncertainty of the pooled variance. The standard deviation is that of the individual statistic, already averaged over trials and adjusted for the benchmark.

| Individual standard deviation | Power if the true difference is zero | Power if the true difference is one point |
|--:|--:|--:|
| 4 | 99.5% | 89.2% |
| 5 | 93.9% | 72.4% |
| 6 | 78.3% | 55.7% |
| 7 | 56.4% | 40.1% |
| 8 | 33.8% | 25.0% |
| 10 | 3.0% | 2.4% |

In the scenario with zero true difference, 80 percent is reached only for an individual standard deviation of about 5.92 points or less. With a margin of two points the same power would require 3.94 points or less. This condition makes the constraint on the sample of 300 transparent. The numerical file also includes 480 and 600 persons. The table is an analytic calculation on the individual statistic. A full simulation of the procedure with a structural generator is reported in Section 12.4.

![Price restriction under the two rules and power scenarios of the TOST. These are not experimental results.](figures/prices_and_power.png)

## 12.3 Criterion before freezing

The pilot checks comprehension, completion of the windows, censoring, sensitivity to the grid, differences in error between the lists with an announced value and the task, variability of the final mean and plausibility of the measurement specifications. It also fixes the length of the windows by the rule of Section 8. Comprehension interviews follow the decisions. The sign of the preliminary effect is not used to select the primary hypothesis.

The entire analysis procedure is then simulated, including pairs, sessions, signals, grids, errors, missing values and refitting. For H1 the grid of effects of interest includes a mean degree of 0.15 and 0.25, with heterogeneity, attraction and pull alternatives, under the two rules of Section 6.2. For H2 it includes true differences of zero and one point. The nuisance parameters use pilot estimates and conservative scenarios of dispersion and dependence.

The criterion requires at least 80 percent power for H1 at 0.15 with the pull estimated, and for H2 at zero difference, and at least 60 percent for H2 at a difference of one point. The simulations have at least 2,000 replications and the threshold is applied to the lower bound of the 95 percent Monte Carlo interval. Type-one error is also checked, including the scenarios with attraction or pull and without neglect. The design tolerance for a nominal 0.025 test is a rejection rate not above 0.035 at the upper bound of the Monte Carlo interval, and 0.065 for the test of Section 10.3 at its nominal level of 0.05. If H1 fails the power criterion with the pull estimated, placebo and revelation trials are converted into single-seller trials and the simulation is repeated.

If N equal to 300 does not pass the criterion, increments of sixty persons up to 600 are considered, keeping balance across protocols and sessions. If even the maximum does not pass the criteria, the design is revised before the main data and the project is updated. The equivalence margin is not widened after seeing the data, and an incapable test is not presented as confirmatory.

The pilot has not been run. The full simulation at the design parameters has been run for the design with 22 trials and for the shorter variant, and is reported in Section 12.4. At the pilot stage it is repeated with the nuisance parameters estimated from the pilot, and that run decides the final sample size.

## 12.4 Simulation of the analysis procedure

The program `full_simulation.py` generates data from the measurement model of Section 10.1 and applies the entire procedure, for the design with 22 purchase trials and for the shorter variant of Section 4.1. The program calls them `full` and `compact`.

For H1 each replication has 100 persons in S, fifty pairs. The two members of a pair share the draws of the single-seller trials, and all persons have independent individual effects. Each person answers the intermediate lists of the joint trials, the lists of the single-seller trials and sixteen lists with an announced value. The prior and the certificates enter the belief with unit weights, and the individual intercepts have a standard deviation of 0.3 on the scale of the log-odds. Individual degrees have a standard deviation of 0.15 around the mean of the scenario and are independent of the intercepts. The attraction toward the center is 10 percent in the purchase trials and in the lists with an announced value. The individual understatement has a mean of one point and a standard deviation of one point. The error of a list has a standard deviation of four points, with correlation 0.30 between the two lists of the same trial, and responses are censored to unit intervals and to the grid edges. In S the intermediate measurement falls in the first or in the second window, balanced as in Section 8.

The estimator is the interval-censored likelihood of Section 10.1. The three individual effects, namely the understatement, the belief intercept and the degree, and the error component common to the two lists of a trial are integrated by adaptive Gauss-Hermite quadrature in the sense of Pinheiro and Bates (1995), with three nodes for the first and five for each of the others. The maximization uses the analytic gradient. The model has fourteen parameters with the rule weight at zero and fifteen with a free weight, and none of them is treated as known. The command `python3 full_simulation.py check` prints the agreement of the gradient with numerical differences and the accuracy of the quadrature against finer grids.

Nine scenarios vary the mean degree, the pull, the rule that generates the prices and the list error.

| Scenario | Mean degree | Pull | Rule that generates the prices | List error | Free rule weight estimated |
|:--|--:|--:|:--|--:|:--|
| A | 0.00 | 0.00 | Averaging | 4 | No |
| B | 0.00 | 0.10 | Averaging | 4 | No |
| H | 0.00 | 0.00 | Dampening | 4 | No |
| C | 0.15 | 0.00 | Averaging | 4 | No |
| D | 0.15 | 0.10 | Averaging | 4 | Yes |
| N | 0.15 | 0.00 | Averaging | 6 | No |
| E | 0.25 | 0.00 | Averaging | 4 | Yes |
| F | 0.25 | 0.00 | Dampening | 4 | Yes |
| G | 0.25 | 0.10 | Weight 0.5 | 4 | Yes |

In scenario H the mean degree is zero and the prices follow the dampening rule. This is the case of Section 6.2 in which the test under the averaging rule is not exact. The model with a free rule weight is estimated in scenarios D, E, F and G. For H2 the generator adds pair and session effects, builds the observable index of Section 10.2 on the final lists of the joint trials, averages it by pair, and applies the session fixed-effects regression with the two one-sided tests. The pilot rule is simulated on 36 persons with the analytic power of Section 12.2. The bootstrap over pairs is computed on one example dataset for each variant, because repeating it inside every replication would multiply the computation by its number of replications.

The certifying run uses 2,000 replications for each scenario of H1 and H2 in each variant, 2,000 simulated pilots and 1,999 bootstrap replications, with fixed seeds independent of the number of worker processes. It ran on eight processes of an Apple silicon laptop and was completed on December 3, 2026. A scenario of H1 takes 13 to 20 minutes when only the model with the rule weight at zero is estimated and 23 to 41 minutes when the model with a free weight is estimated as well, about seven and a half hours for the two variants together.

| H1, design with 22 trials, 100 persons in S | Asymptotic threshold 3.841 | Calibrated threshold 5.757 | Mean estimate | Root mean squared error | Mean estimated pull |
|:--|--:|--:|--:|--:|--:|
| A | 2.4% | 0.7% | 0.000 | 0.025 | 0.000 |
| B | 2.5% | 0.7% | 0.000 | 0.026 | 0.100 |
| H | 6.3% | 2.5% | 0.010 | 0.024 | 0.000 |
| C | 100.0% | 100.0% | 0.150 | 0.024 | 0.000 |
| D | 100.0% | 100.0% | 0.150 | 0.025 | 0.099 |
| N | 99.3% | 97.3% | 0.150 | 0.033 | -0.001 |
| E | 100.0% | 100.0% | 0.250 | 0.024 | -0.001 |
| F | 100.0% | 100.0% | 0.168 | 0.085 | 0.003 |
| G | 100.0% | 100.0% | 0.208 | 0.048 | 0.101 |

| H1, shorter variant, 100 persons in S | Asymptotic threshold 3.841 | Calibrated threshold 5.593 | Mean estimate | Root mean squared error | Mean estimated pull |
|:--|--:|--:|--:|--:|--:|
| A | 2.1% | 0.9% | -0.002 | 0.027 | 0.000 |
| B | 3.0% | 1.5% | 0.000 | 0.028 | 0.100 |
| H | 5.9% | 2.5% | 0.010 | 0.025 | 0.000 |
| C | 100.0% | 100.0% | 0.150 | 0.027 | 0.000 |
| D | 100.0% | 99.8% | 0.151 | 0.026 | 0.099 |
| N | 97.7% | 94.5% | 0.150 | 0.036 | 0.000 |
| E | 100.0% | 100.0% | 0.249 | 0.025 | 0.000 |
| F | 100.0% | 100.0% | 0.166 | 0.087 | 0.004 |
| G | 100.0% | 100.0% | 0.208 | 0.049 | 0.101 |

When prices follow the averaging rule the asymptotic test is close to its nominal level. In scenario H it rejects a true null in 6.3 percent of replications in the design with 22 trials, with Monte Carlo upper bound 0.074, above the tolerance of 0.035 of Section 12.3, and in 5.9 percent in the shorter variant. The averaging rule reads the prices of that scenario as a mean degree of 0.010, close to the value anticipated in Section 6.2. By the rule of Section 10.1 the critical value is therefore calibrated under the less favorable of the two rules. It is the value at which, among the replications of scenario H, the share of positive estimates with a likelihood-ratio statistic above it equals 2.5 percent, and it equals 5.757 in the design with 22 trials and 5.593 in the shorter variant. At this value the upper bound of the rejection rate is 0.032 in scenario H and at most 0.020 in scenarios A and B.

The calibration costs little power. At a mean degree of 0.15 the calibrated test rejects in every replication of the design with 22 trials when the list error is four points, with and without pull, and in 97.3 percent when it is six points, with Monte Carlo lower bound 0.966. In the shorter variant the lowest power is 94.5 percent, with lower bound 0.934. The criterion of Section 12.3 on the power of H1 with the pull estimated is met in both variants, so the placebo and the revelation trials are not converted into single-seller trials. With real data this calibration becomes the parametric bootstrap that Section 10.1 declares as the primary test.

A pull of 0.10 is estimated at 0.100, with a standard deviation of 0.014 across replications, and does not move the estimate of the degree. Under the averaging rule the estimate of the mean degree is centered, with a root mean squared error of about 0.025 at a list error of four points and of 0.033 at six. In the scenarios generated by the averaging rule the attraction is recovered at 0.10, the list error at 4.00, its correlation between the two lists of a trial at 0.30 and the mean understatement at one point. When the dampening rule generates the prices at a mean degree of 0.25, the model with the rule weight at zero is misspecified. It reports a mean degree of 0.168, a gap that the rule weight removes, and a mean understatement of 1.14 points.

| Scenario | Rejection of the averaging rule, 22 trials | Mean weight | Mean degree with a free weight | Rejection of the averaging rule, shorter variant | Mean weight | Mean degree with a free weight |
|:--|--:|--:|--:|--:|--:|--:|
| D | 5.2% | -0.01 | 0.149 | 5.0% | -0.01 | 0.150 |
| E | 5.0% | -0.01 | 0.250 | 4.3% | -0.01 | 0.249 |
| F | 100.0% | 1.00 | 0.251 | 100.0% | 1.00 | 0.250 |
| G | 98.9% | 0.50 | 0.249 | 96.8% | 0.50 | 0.250 |

The table reports the share of replications in which the null of H1 and the averaging rule are both rejected, since the third hypothesis is examined after the first. The critical value of the test of Section 10.3 is calibrated on the scenarios generated by the averaging rule. It equals 2.509 in the design with 22 trials and 2.926 in the shorter variant, against 2.706 for the chi-square approximation, and the Monte Carlo upper bound of the rejection rate of a true averaging rule is at most 0.062, within the tolerance of 0.065. When the dampening rule generates the prices at a mean degree of 0.25 the averaging rule is rejected in every replication of both variants, the estimated weight has a mean of 1.00, and the mean degree is recovered at 0.25. With a true weight of one half and a pull of 0.10 the averaging rule is rejected in 98.9 percent of replications, and in 96.8 percent in the shorter variant. By the rule of Section 10.3 the question on the form of the neglect is a preregistered hypothesis.

| Scenario | No pull rejected, 22 trials | No neglect rejected, 22 trials | No pull rejected, shorter variant | No neglect rejected, shorter variant |
|:--|--:|--:|--:|--:|
| A | 4.6% | 2.3% | 5.1% | 1.5% |
| B | 97.7% | 2.3% | 96.7% | 1.8% |
| H | 5.5% | 2.5% | 4.7% | 2.5% |
| C | 5.0% | 98.6% | 5.5% | 96.5% |
| D | 93.2% | 98.1% | 93.2% | 96.6% |
| N | 4.5% | 78.4% | 4.6% | 71.2% |
| E | 5.0% | 100.0% | 4.5% | 100.0% |
| F | 3.3% | 100.0% | 5.4% | 99.6% |
| G | 91.9% | 100.0% | 91.6% | 100.0% |

The comparison of the gaps of Section 10.4 rejects the absence of a pull in 92 to 98 percent of replications when the pull is 0.10, and at rates around its nominal level of 5 percent otherwise. For the corrected comparison between partners the critical value of the ratio is calibrated in the same way as that of H1. It equals 1.942 in the design with 22 trials, where the normal value of 1.960 also holds the level, and 2.186 in the shorter variant, where the normal value rejects a true null in up to 3.8 percent of replications. At the calibrated value the comparison detects a mean degree of 0.15 in more than 98 percent of replications when the list error is four points and in 78.4 percent when it is six. In the shorter variant the two figures are about 96.5 and 71.2 percent.

| H2 scenario, 300 persons | True difference zero | True difference one point | Implied individual SD | Correlation within pairs |
|:--|--:|--:|--:|--:|
| List error 4, pair effect 2, design with 22 trials | 99.7% | 93.1% | 3.9 | 0.23 |
| List error 6, pair effect 3, design with 22 trials | 95.4% | 82.6% | 4.5 | 0.37 |
| List error 4, pair effect 2, shorter variant | 98.8% | 92.0% | 4.1 | 0.20 |
| List error 6, pair effect 3, shorter variant | 95.3% | 79.6% | 4.7 | 0.32 |

With 300 persons the criteria of Section 12.3 for H2 are met in both scenarios and in both variants, also at the lower bound of the Monte Carlo interval. The individual standard deviation implied by the model stays below the threshold of 5.92 of Section 12.2. The pilot rule selects 300 in 99.95 percent of the 2,000 simulated pilots of each variant, with mean realized power 0.998 in the design with 22 trials and 0.994 in the shorter variant. The numerical files also include the sample sizes from 360 to 600.

On the example dataset of the design with 22 trials, with true degree 0.15, the point estimate is 0.173, the likelihood-ratio statistic is 44.9, and the 2.5 percent lower bounds of the bootstrap over pairs are 0.124 in the basic version and 0.122 in the percentile version. On the example dataset of the shorter variant the point estimate is 0.124, the statistic is 19.1 and the bounds are 0.066 and 0.064. All bounds are above zero.

Every criterion of Section 12.3 is met in both variants with the calibrated critical values. The command `python3 full_simulation.py criteria - - full` prints the list for the design with 22 trials, and the same command with `compact` prints it for the shorter variant. The per-replication values are in `design_data/replications_H1_*.csv`, the calibrations in `design_data/calibrated_H1_*.csv` and the outcomes of the criteria in `design_data/criteria_*.csv`.

Six further scenarios, added after the certifying run with seeds of their own and outside the criteria of Section 12.3, ask what the test of H1 does when the errors of the lists are not normal with a common scale, every other value being that of scenarios A and C. In J and K the errors follow a Student distribution with four degrees of freedom, rescaled to four points and with the same correlation within a trial. In L and M each stated threshold is replaced with probability 0.10 by the center of its list, as if one answer in ten were given without attention. In P and Q the errors are normal and their standard deviation is two points in the lists with an announced value and four in the purchase trials, the case that Section 10.1 indicates as the one to be expected.

| Scenario | Departure | Mean degree | Rejection at 3.841, 22 trials | Rejection at the calibrated threshold, 22 trials | Mean estimate, 22 trials | Rejection at the calibrated threshold, shorter variant | Mean estimate, shorter variant |
|:--|:--|--:|--:|--:|--:|--:|--:|
| J | Heavy tails | 0.00 | 2.7% | 1.0% | 0.000 | 0.8% | -0.001 |
| K | Heavy tails | 0.15 | 100.0% | 100.0% | 0.149 | 99.9% | 0.149 |
| L | Lapses to the center | 0.00 | 3.5% | 1.5% | -0.001 | 2.2% | 0.003 |
| M | Lapses to the center | 0.15 | 97.7% | 94.4% | 0.151 | 89.7% | 0.153 |
| P | Two error scales | 0.00 | 3.2% | 1.1% | -0.001 | 1.0% | -0.003 |
| Q | Two error scales | 0.15 | 100.0% | 100.0% | 0.150 | 99.9% | 0.149 |

At the calibrated thresholds the level holds in all six scenarios and both variants, and the estimate of the mean degree stays centered. Lapses are absorbed by the instrument parameters, with an attraction estimated at 0.19 and an error of about six points, since a threshold at the center with probability 0.10 keeps the form of the measurement model in the mean. The corrected comparison between partners keeps its level and its power at a mean degree of 0.15 falls to 76.9 percent with lapses, 65.4 percent in the shorter variant. With two error scales the model estimates a common error of 3.44 points, 3.25 in the shorter variant, and the comparison between partners keeps its level and its power. The values are in `design_data/departures_H1_*.csv`.

Three limits remain. The level of the bootstrap over pairs is not certified by this run, for the computational reason given above, which is why Section 10.1 keeps it as a robustness check. The generator belongs to the model that is estimated, apart from the rule and the four scenarios above, so a misspecified belief equation, or lapses whose frequency depends on the seller or on the selection, are left to the sensitivity analyses of Section 10.1. The nuisance parameters are design values, and the run is repeated at the pilot estimates before the main sessions, as Section 12.3 requires.

![Simulation of the analysis procedure in the design with 22 trials. Left, rejection rates of H1 by scenario at the asymptotic and at the calibrated threshold. Right, share of replications in which the averaging rule is rejected after a rejection of H1. No experimental data.](figures/simulation_full.png){width=6.2in}
