# Write-up outline: the analysis (methods and results)

This is the methodology decision log (`methodology_decision_log.md`) rewritten in the order a methods section reads. Each item covers:
- what we did
- the equation, where there is one
- why we did it
- the literature behind it: **supports**, **qualifies** (supports with a caveat), **contradicts** or **tangential**, with page, section or table numbers, or "no paper" where none was used

**Labels:**
- "Your decision" marks choices you made.
- "Fill-in" marks choices I made so the pipeline could run, which you have not discussed.

**Course notes** are cited as L3–4 (Lasso and variations), L5, L6 and L10, with PDF page numbers.

**Results** (section 7) come from the 2026-12-07 run: village folds, 1 repeat, channels only.

---

## 1. The prediction problem
- **Outcome:** y_i = 1 if household i took up microfinance, 0 otherwise. Main sample: 3,800 surveyed non-leader households in 43 villages, take-up 18.97%. Comparison sample: all 8,441 non-leaders.
- **Target:** a probability p̂(x_i) = P(y_i = 1 | x_i) for a household in a village the model has never seen.
- **Prediction, not causation.** No coefficient is read as an effect, and no standard errors are reported on single features (your decision, data log "What the analysis is for").
  - Lit: L3–4 p. 9: lasso "targets prediction rather then learning about specific model parameters." The asymptotic distribution is unknown, "so we cannot construct confidence intervals." **Supports.**
  - Lit: Shalizi and Thomas (2011), abstract: homophily and contagion are "generically confounded." **Supports.** Network predictors can't be read as influence.
  - Lit: Mullainathan and Spiess (2017), p. 97: "Similar predictions can be produced using very different variables." **Supports** not reading which variables were selected.
- **What a causal version would need, and why we don't attempt it.** Double lasso needs selection on observables. A household's closeness to leaders reflects its own choice of ties, and is likely confounded by unobserved traits such as credit demand. Neighbors' take-up also affects the household's own outcome, so households are not independent (see the earlier discussion, and Shalizi and Thomas 2011). Deferred.

## 2. The models, as equations
The logit is the common core: P(y = 1 | x) = Λ(β₀ + x′β), where Λ(z) = 1/(1 + e^(−z)). Its log-likelihood is
ℓ(β) = Σᵢ [yᵢ log Λ(β₀ + xᵢ′β) + (1 − yᵢ) log(1 − Λ(β₀ + xᵢ′β))].
Features are standardized inside each training set before any penalized fit.

**2a. Lasso logit, λ by cross-validation (your decision)**
- **Equation:** β̂(λ) = argmin −(1/n)ℓ(β) + λ‖β‖₁.
- **λ grid:** 30 values, from the λ at which nothing is selected down to 1/1000 of it (fill-in).
- **Two λ values reported:** the one with the lowest inner-CV log loss (`lasso_cv_min`), and the largest within one standard error of that (`lasso_cv_1se`, sparser).
- **Why:** it predicts well with many correlated features and keeps predictions in [0, 1].
- Lit: L6 §1.5, p. 7: "l1-penalized Logit estimator … implemented in most standard packages." **Supports.**
- Lit: L3–4 p. 5: CV is "very good at out-of-sample prediction but very bad at variable selection." **Supports** reporting the 1-SE λ too.
- Lit: Friedman, Hastie and Tibshirani (2010), §6: the 1-SE rule "errs on the side of parsimony." **Supports.**

**2b. Plug-in lasso and post-lasso (your decision)**
- **Equation:** λ = λ₀/(2n), with λ₀ = (c/2)·√n·Φ⁻¹(1 − g/(2p)), c = 1.1 and g = 0.1/log n. (Written g to avoid a clash with the relaxed-lasso weight γ below.) This is the logit version in the `hdm` package (`rlassologit`).
- **Post-lasso:** an unpenalized logit refit on the selected features: maximize ℓ(β) subject to β_j = 0 for every j not selected.
- **Why:** a theory-based penalty with no CV, the course's BCCH idea applied to a 0/1 outcome.
- Lit: L3–4 §1.3.1, p. 8: post-lasso "avoids shrinkage." **Supports.**
- Lit: Belloni and Chernozhukov (2013): post-lasso does "at least as well as Lasso" in convergence rate, with "smaller bias." **Supports.** Linear model.
- Lit: Chernozhukov, Hansen and Spindler (2016): `rlassologit` is implemented "in an analogous manner." **Supports.** The formula is taken from the package source.

**2c. Relaxed lasso (your decision)**
- **Equation:** the linear predictor γ·(lasso fit) + (1 − γ)·(post-lasso fit), with λ and γ ∈ {0, 0.1, …, 1} chosen together by inner CV.
- **Why:** it chooses how much shrinkage to keep. With a weak signal, full post-lasso can be worse than the lasso.
- Lit: Meinshausen (2007), §5: lasso-then-OLS "is performing very much worse than ordinary Lasso for low signal-to-noise ratios." **Supports** relaxing instead of using post-lasso alone.
- Lit: Hastie, Tibshirani and Tibshirani (2020), §3.5: "The relaxed lasso provides altogether the top accuracy results." **Supports.** Linear-model simulations.

**2d. Elastic net (your decision; grid is a fill-in)**
- **Equation:** β̂ = argmin −(1/n)ℓ(β) + λ[α‖β‖₁ + (1 − α)/2·‖β‖₂²], with α ∈ {0.1, 0.5, 0.9, 0.95, 1} and λ chosen together by inner CV.
- **Why:** many features are near-copies (for example visit-go and visit-come, or several measures of one channel). The lasso keeps one of a correlated group arbitrarily, while the elastic net tends to keep or drop them together.
- Lit: L5 p. 2: elastic net for collinear regressors. **Supports.**
- Lit: Zou and Hastie (2005), §1 and §2.3: the lasso "does not care which one is selected"; the elastic net has the "grouping effect." **Supports.** The theorem is for squared loss.
- Lit: Friedman, Hastie and Tibshirani (2010), §2: α just below 1 "removes any degeneracies." **Supports** the grid.

**2e. Random forest (your decision; grid is a fill-in)**
- **Model:** an average of B trees, p̂(x) = (1/B)·Σ_b T_b(x). Each tree is grown on a bootstrap sample and tries mtry random features at each split.
- **Settings:** mtry ∈ {5, 8, 15, 30, 60} and minimum leaf ∈ {1, 5, 20}, tuned on inner-CV log loss with 250 trees. The final forest has 500 trees.
- **Why:** it captures interactions and non-linearities (for example a channel mattering only for some castes) without specifying them, and handles the many correlated features.
- Lit: L10 pp. 1–2: bootstrap, random feature subsets, averaging; tune p. **Supports.**
- Lit: Breiman (2001), §2.1: forests "do not overfit as more trees are added." **Supports** a fixed, large number of trees.
- Lit: Probst, Wright and Boulesteix (2019), §4: "mtry is most influential." **Supports** tuning mtry.

**2f. Boosted trees (your decision; settings are fill-ins)**
- **Model:** F_M(x) = F_0 + Σ_m ν·f_m(x), where F_0 is the log-odds of the training base rate and each small tree f_m fits the negative gradient of the log loss at F_(m−1), and p̂ = Λ(F_M).
- **Settings:** LightGBM, ν = 0.05, number of leaves ∈ {4, 8, 16, 32}, the number of trees M by early stopping on the inner validation villages, and subsampling of 0.8.
- **Why:** it reduces bias with shallow trees and is the strongest standard learner for tabular data.
- Lit: L10 pp. 4–6: boosting with small trees; tune tree size. **Supports.**
- Lit: Friedman (2001), §5: "Decreasing the value of ν increases the best value for M"; Table 1: smaller ν gives "higher accuracy." **Supports** a small fixed ν with M tuned.
- Lit: Ke et al. (2017), §5.2: leaf-wise growth, early stopping. **Supports.**

**2g. Baselines and a reference**
- **Base rate:** p̂ = ȳ_train for every household. Its Brier score is about ȳ(1 − ȳ): 0.1538 on main and 0.1444 on the comparison sample. A model has learned something only if it scores below this.
- **Plain logit** on covariates (block C), nearly unpenalized.
- **Village-mean oracle (a reference, not a model):** each household gets its own village's actual take-up rate. It scores 0.1453 on main and 0.1380 on the comparison sample.
  - It shows how much of the score is between-village variation.
  - Our models can't use village identity: folds hold out whole villages, and no village-level features are included. They can use only the part of village differences that household features carry (for example, leader counts rise with the number of leaders in a village).
- Lit: Mullainathan and Spiess (2017), Table 1: compare against a simple reference. **Supports.** No paper prescribes the base rate or the oracle; both are our reference points.

## 3. How models are tested: nested cross-validation by village
- **What we did:**
  - **Outer loop:** 5 folds of whole villages, about 8–9 villages each, dealt so each fold has a similar spread of village take-up.
  - **Inner loop:** inside each outer training set, 5 more village folds tune λ, α, γ, mtry, leaf size and tree size.
  - **Every step is refit on the training villages only:** standardizing, dropping constant columns, tuning and refitting.
  - **The same outer folds** are used for every model, feature set and sample.
- **What the score means:** how well take-up is predicted in a new village like these 43.
- **Split rule:** flagged (your idea of household-level folds is available as `MF_SPLIT=household`). Village folds are the current default, a fill-in pending your decision.
- Lit: Roberts et al. (2017), abstract only: ignoring grouped structure causes "serious underestimation of predictive error." **Supports** village folds.
- Lit: Cawley and Talbot (2010), p. 2080: selection "must be … performed afresh every time a model is fitted." The bias from skipping this is "of comparable magnitude to differences in performance between learning algorithms." **Supports** nested CV.
- Lit: Varma and Simon (2006): non-nested CV reported 37.8% error when the truth was 50%. **Supports.**
- Lit: ESL §7.10, p. 246: CV "must be applied to the entire sequence of modeling steps." **Supports** standardizing inside the folds.
- Lit: Bates, Hastie and Tibshirani (2024), p. 1: CV estimates the error of models "fit on other unseen training sets." **Qualifies** what the number means.

## 4. How predictions are scored
- **Primary:** the Brier score, (1/n)·Σᵢ (yᵢ − p̂ᵢ)², on held-out households (your decision).
- **Also reported:** log loss, −(1/n)·Σᵢ [yᵢ log p̂ᵢ + (1 − yᵢ) log(1 − p̂ᵢ)], used for all inner tuning. AUC and a calibration plot are secondary.
- **Improvement over the base rate:** (Brier_base − Brier_model)/Brier_base.
- **Why not accuracy:** at 18.97% take-up, predicting no one is already 81% accurate.
- Lit: L3–4 p. 5: held-out squared error is the course's criterion. **Supports** Brier.
- Lit: Gneiting and Raftery (2007), p. 359: proper scores "encourage the forecaster … to be honest." The Brier and log scores are strictly proper. Accuracy is "neither differentiable nor strictly convex" (p. 363). **Supports.**
- Lit: Gneiting and Raftery, p. 362: scores are comparable only on "exactly the same set of forecast situations." **Supports** the shared folds.

## 5. Which features: four blocks, all 15 subsets
- **The blocks:**
  - **C:** household covariates, caste and survey flags (32)
  - **O:** own network position (96: degree, 2-step reach, average neighbor degree, eigenvector centrality, k-core, harmonic closeness, betweenness and clustering, for each of the 12 channels)
  - **L:** leader ties (96: steps to the nearest leader as 1 / 2 / 3+ / none, leaders within 1, 2 and 3 steps, and the share of neighbors who are leaders, for each channel)
  - **N:** neighborhood (11: contacts' housing and similarity on religion, wealth and caste; a neighbor is anyone tied on any channel)
- **Channels only (your decision, 2026-12-07):** the combined layer is left out of O and L, so each network feature names one type of tie. The reasons and literature are in the data write-up, section 6.
- **All subsets (your decision):** every non-empty subset of {C, O, L, N} is fit with every model, 15 feature sets × 2 samples. Every one of the 24 orders of adding blocks passes only through these sets.
- **Summarizing the 24 orders (fill-in):**
  - The value of a set is the drop in Brier score from the base rate: v(S) = Brier(base) − Brier(S), with v(∅) = 0.
  - Block j's share is its added value averaged over all orders:
    φ_j = (1/24)·Σ over orders π of [v(S_π,j ∪ {j}) − v(S_π,j)], where S_π,j is the set of blocks before j in order π.
  - This is the Shapley value of the block, and Σ_j φ_j = v(C+O+L+N).
  - Also reported: each block's added value by position (first to last).
- **Why:** with correlated blocks, a block's added value depends on what is already in. Own position explains 68% of the variance of visit-go "leaders within 2 steps" (R² 0.68, channel features only, main sample); across all 96 leader-tie columns the average R² on own position is 0.32, so in the old fixed order leader ties could only add what own position had missed. Averaging over orders removes the arbitrary order.
- Lit: Covert, Lundberg and Lee (2020), SAGE, §2.1: predictive power is "the reduction in risk over the mean prediction." That is our v(S). **Supports.**
- Lit: same paper, §3.1: Shapley values are "the unique credit allocation scheme that satisfies a set of fairness axioms," and "sum to the total improvement over the empty set." **Supports.**
- Lit: same paper, §4: training "linear models with every combination of features" is "often impractical due to the need for model retraining." **Qualifies**: with 4 blocks it is affordable (15 fits per model).
- Lit: same paper, §2.3: leaving one feature out fails with correlated features ("two perfectly correlated features … would both be deemed unimportant"). **Supports** averaging over orders rather than leave-one-block-out. The paper works with single features; ours are blocks.
- Lit: Mullainathan and Spiess (2017), p. 97. **Supports** valuing blocks rather than single variables.
- **Which channels the penalized models keep:** the share of outer folds in which each channel's features were selected, from lasso (CV) and elastic net on the full set. Descriptive only.
  - Lit: Zou and Hastie (2005), §1. **Qualifies**: with correlated channels, a zero does not mean irrelevant.
  - Lit: Mullainathan and Spiess (2017), pp. 96–97: "few stable patterns overall." **Qualifies.**

## 6. How models and feature sets are compared
- **Headline score:** pooled out-of-fold predictions, where every household is predicted once while its village was held out.
- **Differences** between models or feature sets are computed fold by fold on the same held-out villages, reported as a mean, a range and the number of folds improved. No p-values (fill-in).
- **Noise level:** changing the fold assignment alone moved scores by about 0.001, so differences smaller than that are not distinguishable from noise.
- Lit: Bengio and Grandvalet (2004), p. 1089: no unbiased estimator of the CV variance; naive estimates "grossly underestimate variance." A paired difference on the same splits "avoids the additional variability due to train/test splits" (p. 1094). **Supports.**
- Lit: Nadeau and Bengio (1999): t-tests on CV are "liberal." **Supports** no p-values. A corrected test could be added later.

## 7. Results
**What the run shows** (channels only, all 15 feature sets, village folds, 1 repeat; independently verified: every score recomputed, set C reproduces the old B1 exactly, Shapley shares recomputed). Figures and tables: `analysis/results/village_r1_channels/report/` (see its `index.md`).
- **Against the base rate (main, 0.1538):** covariates alone (C) give 0.1507–0.1516 for the six main models (1.4–2.0% better). The best full-set score is the random forest at 0.1507 (2.0%). The elastic net's full set (0.1510) is no better than its C (0.1509). The village-mean oracle is 0.1453, so the best model gets about a third of the way from the base rate to what knowing each village's rate would give.
- **Each block's share, averaged over all 24 orders (main, drop in Brier):**
  - Covariates: +0.0011 to +0.0016 in every main model.
  - Neighborhood: +0.0005 to +0.0012, except boosting at +0.0002.
  - Own position: −0.0004 to +0.0006. Only the forest is positive, and plug-in post-lasso is −0.0020.
  - Leader ties: −0.0005 to 0.0000 in every model.
  - Fold ranges straddle zero for O, L and N.
- **On their own (main):** own position alone and leader ties alone score at or worse than the base rate. Neighborhood alone is nearly as good as covariates (elastic net 0.1512 against 0.1509), and the network blocks together (O+L+N) beat the base rate in 5/5 folds for the elastic net and the forest. But adding them to C gains nothing. The network information overlaps with what covariates already carry.
- **Comparison sample (all 8,441 non-leaders, base 0.1444):** every block adds a little. Elastic net shares: C +0.0024, N +0.0012, L +0.0003, O +0.0002. The best full set is boosting at 0.1397 (3.3%).
- **Relied on is not the same as needed.** Shuffling own position in the fitted full-set forest raises its Brier by 0.0022, as much as neighborhood. Yet the forest without own position does about as well. When own position is present, the model uses it, but other blocks substitute for it.
- **Which ties the models use (descriptive):** visiting (visit-go, visit-come), give-advice, medical and non-relative channels carry the largest permutation importance. Kerosene/rice and help-decision are near zero or negative, meaning what the model learned from them does not carry over to new villages. Elastic-net coefficients: lower take-up for general caste, private electricity and contacts with private electricity or more beds. Higher take-up for SC households and for eigenvector centrality in the visiting channels.
- **Ranking and lift:** AUC is about 0.58–0.61 pooled and 0.57–0.62 within villages, so the models rank households inside a village as well as across villages. Take-up among the top 20% of predictions is about 24–28%, against 19% overall (lift about 1.3–1.5).
- **Learning curve:** on main the elastic net's gain levels off from about 2,300 training households, with C and the full set equal. On the comparison sample the full set gains more with size, and stays above C.
- **Tuning grids are too narrow** (verification):
  - Forest min_leaf = 20, the largest value, is chosen in 98% of fits, and mtry = 5, the smallest, in about half.
  - Boosting picks the smallest num_leaves = 4 in most fits.
  - The elastic net picks α = 0.1, the most ridge-like value, in 70–84% of fits.
  - Lasso 1-SE keeps nothing in 63/75 main fits, so it is effectively the base rate.
  - Widening these grids is flagged for your decision. It could change the tree models' scores slightly.

**Framing:**
- **Networks predict how much a village adopts more than which households adopt.**
  - Main sample: network blocks add nothing beyond covariates. Leader ties have zero or negative value in every model.
  - Almost every household is one step from a leader through some tie, so access is near-universal (data write-up §10b).
  - Lit: BCDJ Table 3, network effects at the village level. **Supports.**
- **What the network carries overlaps with covariates.** Neighborhood and network blocks predict on their own but add nothing once covariates are in. That is consistent with homophily.
  - Lit: Shalizi and Thomas (2011), §3.1, p. 15: "Social type is an indirect cue to network neighborhood." **Supports.**
- **Within-village prediction is hard.**
  - Lit: Banerjee, Karlan and Zinman (2015), p. 2: "It is difficult to predict microcredit use even with a rich set of baseline characteristics." **Supports.**
  - Lit: Salganik et al. (2020): "only slightly better than those from a simple benchmark model." **Supports.**
  - Lit: Lundberg et al. (2024): "irreducible error … cannot be reduced by a new learning procedure." **Supports.**
- **Headline figures for the write-up:** `report/00_headline/`. Start with:
  - `block_shares_main.png`
  - `brier_by_set_main.png`
  - `order_paths_main.png`
  - `leader_steps_by_channel_main.png`
  - `by_village_main.png`
  - `permutation_channel_main.png`
  - `coefficients_top30_elastic_net_main.png`
  - `lift_main.png`

## 8. Limitations
- **Prediction, not causation** (section 1).
- **Network features are measured from a 46% sample.** Paths and centralities run through unsurveyed households. Lit: C&L p. 40, bias "of unclear sign and magnitude." **Qualifies** every network result.
- **One repeat of the fold assignment,** with differences near the noise level. `MF_REPEATS=5` would take about 4 hours.
- **Village folds measure new-village prediction.** They may be pessimistic for households in villages already seen (Roberts et al. 2017, abstract).
- **Choices I filled in:** village folds as the default while the split is flagged, the order-averaged (Shapley) summary, the village-mean oracle, dropping constant columns inside folds, fold-paired comparisons with no p-values, the forest and boosting grids, the α grid and the solver. Check whether chosen values sit at the edge of a grid (notebooks 04 and 05 print the choices).
