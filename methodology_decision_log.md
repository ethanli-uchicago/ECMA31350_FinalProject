# Methodology Decision Log

Project: Microfinance Diffusion: Network Features and Household Take-up (ML in Econ final project). This log covers the modelling stage: notebooks 01 to 06 in `final_project/analysis/`, with shared code in `analysis/models.py`. The data decisions are in `data_treatment_decision_log.md` (Notion: "Part 5").

Each "What I decided" line below is one of three things:
- **Your decision**, from our discussion.
- **FLAGGED**, meaning you asked to come back to it. The line then says what the code does for now, and how to switch it.
- **My fill-in, not yet discussed**, meaning I chose it so the pipeline could run. These are also listed at the end, under "Small details I filled in, for your review".

How literature is cited:
- Each Basis section names the exact source and quotes it, with page, section or table numbers.
- It then says how the source bears on the decision: it **supports** it, **qualifies** it (supports it with a condition), **contradicts** it, or is **silent**.
- It also says where the source's setting differs from ours.
- Course lecture notes are cited as "L3–4" (Lectures 3–4, Lasso and variations), "L5", "L6", "L9" and "L10", with PDF page numbers.
- The papers were read in December 2026. A few were read only through a web tool that returns short quotes. These are marked "(quote via fetch tool; spot-check)". Fuller notes are in `methods_literature_notes.md` (Notion: "Part 6b. Methods literature notes").

### What the models are for

**The problem.** We need to say what a "good" model means here, because it decides everything below: how to score models, and how far to read their coefficients.

**Options.**
- Prediction: rank models by how well they predict take-up for households they were not fit on, and describe which kinds of features help. Pros: matches the data decision "prediction first"; every method here is built for it. Cons: no causal statements and no confidence intervals for single features.
- Inference on one feature (for example double lasso on leader proximity). Pros: a coefficient with a standard error. Cons: needs a focal variable, which you chose not to pick (data log, "What the analysis is for").

**What I decided.** Your decision (data log): prediction first, read descriptively. Double lasso and causal methods stay deferred.

**Basis.**
- **L3–4 p. 9:**
  - "Lasso, as well as other ML methods, targets prediction rather then learning about specific model parameters."
  - "the asymptotic distribution of Lasso and Post-Lasso is unknown, so we cannot construct confidence intervals or test hypotheses."
  - **How this bears on the decision:** it supports reading the lasso results as prediction only, with no standard errors on the selected coefficients.
- **L3–4 p. 7:** lasso can be consistent "even if p is larger than n," but whether it finds the zeros needs "much stronger" conditions, which "has implications on interpretation of the coefficients."
  - **How this bears on the decision:** it supports not reading the selected-variable list as "the" set of predictors.
- **Mullainathan and Spiess (2017), JEP 31(2), full text.**
  - **What it found:**
    - On 10,000 training houses they compare OLS, a tree, lasso, a forest and an ensemble (Table 1, p. 90).
    - Refitting the lasso on different subsamples, "a variable used in one partition may be unused in another. In fact, there are few stable patterns overall" (pp. 96–97).
    - "Similar predictions can be produced using very different variables" (p. 97).
  - **How this bears on the decision:** it supports it. Their setting is house prices, a continuous outcome, but the instability point is general.
- **Athey and Imbens (2019), Annual Review of Economics (quote via fetch tool; spot-check):** "the variable selection that is implicit in these solutions is over-interpreted" (§3.1). It supports the same caution.

### How models are tested out of sample (folds and splitting)

**The problem.** Every model has settings to tune: the penalty λ, the forest's mtry, the boosting tree size. We need held-out data both to tune them and to score the result. Two questions follow: how to split the data, and whether tuning and scoring can use the same held-out data.

What folds are (L3–4 pp. 5–6):
- **Sample splitting:** fit on about 2/3 of the sample, then compute the prediction error on the other 1/3.
- **K-fold cross-validation:** "Split the sample into K subsamples of similar size (typically K = 5, 10)." Each subsample is a fold. Train on the other folds, test on fold k, and choose λ to minimize the summed error.
- L9 p. 4 and the L10 homework (p. 7) use the same CV to tune tree pruning, the forest's p, and the boosting tree size M.

**Options.**
- **Folds of whole villages (grouped CV).** Pros: each held-out fold is villages the model never saw, so the score answers "how well do we predict take-up in a new village." Households in one village share a network and village-level conditions (village take-up ranges from 7% to 44%), so random folds would leak that shared information. Cons: only 43 villages, so each fold is about 8–9 villages and the score is noisy.
- **Folds of random households (your idea).** Treat the village as an unobserved variable, add no village characteristics, and treat every household the same regardless of village. Pros: more, evenly sized folds; every village appears in training. It answers "how well do we predict take-up for other households in villages like these." Cons: neighbors of a test household sit in the training data, and village-level take-up leaks through the network features. So the score is likely higher than for a new village. It also reverses the data-stage rule "split by village" (README, "Rules for the modelling stage").
- **Nested CV versus one level.** If the same folds both pick λ and report the score, the score is too optimistic, because λ was chosen to look good on those folds. Nested CV keeps an outer loop that only scores, and redoes the tuning (an inner CV) inside each outer training set. Pros: an honest score. Cons: about 5 times the computation.
- **A single held-out test set (L3–4 p. 5 style), CV for tuning on the rest.** Pros: simple, like the homework. Cons: the score rests on about 14 villages, and which 14 matters.
- **Repeats.** Rerun the outer split with different random village groupings. Pros: shows how much results move with the grouping. Cons: run time grows with the number of repeats.

**What I decided.** **FLAGGED**, at your request, including your idea of household-level folds.
- What the code does for now (my fill-in, not yet discussed):
  - nested CV, with 5 outer and 5 inner folds, both of whole villages
  - villages dealt to folds so each fold has a similar spread of village take-up
  - 1 repeat
  - the same saved outer folds for every model and both samples
- Both choices are switches, so no code changes are needed once you decide. Results for each setting go to their own folder:
  - `MF_SPLIT=household` runs household-level folds.
  - `MF_REPEATS=5` runs 5 repeats.

**Basis.**
- **Roberts et al. (2017), Ecography 40: 913–929. Abstract only (paywalled; the full text could not be reached).**
  - **What it found:** ignoring hierarchical "(random effects)" structure leads to "serious underestimation of predictive error." Block CV is recommended "wherever dependence structures exist… even if no correlation structure is visible in the fitted model residuals." Blocking "may also unwittingly induce extrapolations… thus overestimating interpolation errors."
  - **How this bears on the decision:** it supports village folds for the "new village" question. It also qualifies them: if the question is about households in villages already seen, which is your idea, blocking can overstate the error.
  - **Where the setting differs:** ecology.
- **Varma and Simon (2006), BMC Bioinformatics 7:91 (quote via fetch tool; spot-check).**
  - **What it found:** with tuning and scoring on the same folds, on data with no signal (true error 50%), "the CV error estimate on the training set averages 37.8% for the optimized Shrunken Centroid classifier." "A nested CV procedure provides an almost unbiased estimate of the true error."
  - **How this bears on the decision:** it supports nested CV.
  - **Where the setting differs:** 40 samples and 6,000 features, which exaggerates the bias compared with our 8,441 rows.
- **Cawley and Talbot (2010), JMLR 11: 2079–2107, full text.**
  - **What it found:**
    - Model selection "must be … performed afresh every time a model is fitted" (p. 2080).
    - The bias from skipping this is "often of comparable magnitude to differences in performance between learning algorithms" (abstract).
    - Tuning outside the loop "clearly exhibits a consistently optimistic bias" on all 13 benchmarks, "even when the number of hyper-parameters is small" (pp. 2102–3, Table 8).
    - A single split-sample estimate "may have a high variance" (p. 2088).
  - **How this bears on the decision:** it supports nested CV over one level. It qualifies the single test set, because of the variance.
- **Hastie, Tibshirani and Friedman, Elements of Statistical Learning, §7.10, full text.**
  - **What it found:**
    - CV "must be applied to the entire sequence of modeling steps" (p. 246).
    - "five- or tenfold cross-validation are recommended as a good compromise" (p. 243).
  - **How this bears on the decision:** it supports doing every step, including standardizing, inside the folds, and supports 5 folds.
- **Bates, Hastie and Tibshirani (2024), JASA, arXiv preprint, full text.**
  - **What it found:**
    - CV estimates "the average prediction error of models fit on other unseen training sets," not the error of the one model you fit (p. 1).
    - "the number of folds has little impact" (p. 16).
  - **How this bears on the decision:** it is silent on grouping; it supports 5 folds being enough.
- **Kohavi (1995), IJCAI, full text.**
  - **What it found:** "We recommend using stratified tenfold cross-validation for model selection," and "repeated runs may be a better approach."
  - **How this bears on the decision:** it supports stratifying the folds (we balance village take-up) and supports repeats.
  - **Where the setting differs:** independent rows, no villages.
- **Not found in any paper read:** a direct comparison of leave-one-village-out against grouped K-fold, or guidance on household-level against village-level folds for network data.

### Which metric ranks the models

**The problem.** Take-up is 0/1 and the models give probabilities. We need one main score, and the score should reward honest probabilities.

**Options.**
- **Brier score:** the mean of (take-up − predicted probability)². Pros: it is the course's own held-out criterion, MSE (L3–4 p. 5, F(λ)), applied to a 0/1 outcome; strictly proper; bounded. Cons: less sensitive to confident misses.
- **Log loss** (the negative mean log-likelihood). Pros: the logit's own objective (L6 pp. 4–6, Example 1); strictly proper; what glmnet tunes on. Cons: unbounded, so one confident miss can dominate.
- **AUC.** Pros: common in applied papers; measures ranking. Cons: ignores whether the probabilities are right; not a proper scoring rule.
- **Accuracy.** Cons: at 17.5% take-up, predicting that nobody takes up is already 82.5% accurate.

**What I decided.** Your decision:
- The Brier score is primary.
- Log loss is also reported, with AUC and a calibration plot as secondary.
- Tuning inside the inner folds uses log loss for every model. Your decision covered the logit models; using it for the forest and boosting is my fill-in, not yet discussed.

**Basis.**
- **L3–4 p. 5 and L6 pp. 4–6:**
  - The course scores models by held-out squared error. For a 0/1 outcome that is the Brier score.
  - L6 Example 1 (pp. 5–6) writes the logit log-likelihood. Log loss is its negative mean.
  - **How this bears on the decision:** it supports both. The course itself uses MSE.
- **Gneiting and Raftery (2007), JASA 102: 359–378, full text.**
  - **What it found:**
    - Proper scoring rules "encourage the forecaster to make careful assessments and to be honest" (p. 359).
    - The Brier score (Example 1) and the log score (Example 3) are strictly proper.
    - The log score "has been criticized for its unboundedness" (p. 363).
    - Scores are "directly comparable if they refer to exactly the same set of forecast situations" (p. 362).
    - The 0/1 (accuracy) score is "neither differentiable nor strictly convex" (p. 363).
  - **How this bears on the decision:** it supports Brier or log loss over accuracy. The p. 362 point supports scoring every model on the same held-out households, which the shared folds do.
  - It is silent on AUC.
- **Friedman, Hastie and Tibshirani (2010), JSS 33(1), full text.**
  - **What it found:** "For logistic regression, we sometimes use the binomial deviance rather than misclassification error" (§6).
  - **How this bears on the decision:** it supports tuning on log loss.
- **Probst, Wright and Boulesteix (2019), WIREs DMKD (quote via fetch tool; spot-check).** They recommend "the Brier score or the logarithmic loss" for evaluating forests (§2.1.4). This supports the same choice for the forest.

### Which features each model sees (nested blocks)

**The problem.** With every model on all 225 features, we can't tell whether the network adds anything beyond household covariates.

**Options.**
- **All 225 only.** Pros: simplest. Cons: can't measure what each feature group adds.
- **Nested blocks:**
  - B1: household covariates, caste and survey flags (32 features)
  - B2: B1 plus own network position (136)
  - B3: B2 plus leader relations (214)
  - B4: B3 plus neighborhood, i.e. all features (225)

  Pros: the change in score from block to block is what each group adds. Cons: 4 times the runs, and the order of blocks matters.
- **Blocks plus layer variants** (combined layer only versus the 12 channels only). Pros: would inform the open combined-versus-channels question. Cons: about twice the runs.

**What I decided.** Your decision: nested blocks.
- Putting the two survey flags (`surveyed`, `caste_from_individual`) in B1 is my fill-in, not yet discussed. You said "covariates and caste only."
- My reason: `surveyed` is needed from the start to absorb the survey artifact in degree.
- Blocks are read from the `group` column of `processed/feature_dictionary.csv`, so they follow any change to the data.

**Basis.**
- **Mullainathan and Spiess (2017), p. 97:** "Similar predictions can be produced using very different variables."
  - **How this bears on the decision:** it supports measuring the value of whole blocks rather than single variables.
- No paper read compares nested-block orderings.

### Which samples

**What I decided.** Your decision: the primary sample (8,441 non-leaders), plus a rerun on the 3,800 surveyed households as a check on the survey artifact (data log, "Read network features with the survey artifact in mind").
- The surveyed file is a subset of the primary rows, so it reuses the primary outer folds and every comparison is on the same households.
- `surveyed` is constant in that file, so it is dropped there automatically.

**Basis.** See the data log (Chandrasekhar and Lewis on sampled networks). No new literature.

### Lasso variant 1: L1-penalized logit, λ by cross-validation

**The problem.** Lasso for a 0/1 outcome, and how to pick λ.

**Options.**
- **Lasso on the logit likelihood (L1-penalized logit).** Pros: predictions stay in 0–1 (L6 p. 1, "Discrete Outcomes"); it is in the course (L6 §1.5, p. 7). Cons: none specific.
- **Linear-probability lasso** (squared error on the 0/1 outcome, as in L3–4). Pros: exactly as taught. Cons: predictions can fall outside 0–1.
- **λ with the lowest CV error, or the largest λ within one standard error of it (1-SE rule).** The minimum is best for prediction. The 1-SE λ is sparser and better for description.

**What I decided.** Your decision: the L1-penalized logit, with λ by inner CV, reported at both the minimum (`lasso_cv_min`) and the 1-SE λ (`lasso_cv_1se`).
- The linear-probability lasso is not run: you did not select it.
- My fill-ins, not yet discussed:
  - a path of 30 λ values, from the λ at which nothing is selected down to 1/1000 of it
  - inner-CV log loss as the criterion

**Basis.**
- **L6 §1.5, p. 7:** "The resulting estimator is known as l1-penalized Logit estimator and it is implemented in most standard packages."
  - **How this bears on the decision:** it supports it.
- **L3–4 p. 5:** CV is "very good at out-of-sample prediction but very bad at variable selection (they tend to select too many variables)."
  - **How this bears on the decision:** it supports reporting the sparser 1-SE λ alongside the minimum.
- **Friedman, Hastie and Tibshirani (2010), JSS, §6:** "We often use the 'one-standard-error' rule … this acknowledges the fact that the risk curves are estimated with error, so errs on the side of parsimony."
  - **How this bears on the decision:** it supports reporting both λ values.
- **Belloni, Chernozhukov and Wei (2016), JBES, arXiv full text, Remark 2.3:** "cross validation typically underpenalize[s] to reduce bias … but tends to select a substantial larger number of variables."
  - **How this bears on the decision:** it agrees with L3–4.

### Lasso variant 2: plug-in penalty, then post-lasso

**The problem.** CV chooses λ for prediction and keeps many variables. The course's theory-based penalties (BRT and BCCH, L3–4 p. 6) choose λ without CV. They are "reasonably good at both out-of-sample prediction and variable selection" (L3–4 p. 5). Those formulas are for the linear model; we need the logit version.

**Options.**
- **The logit plug-in of the `hdm` package (`rlassologit`), then refit an unpenalized logit on the selected features (post-lasso).** Pros: the logit analogue of the course's BCCH and post-lasso; no CV needed. Cons: tuned for clean selection, not lowest prediction loss.
- **Using the linear BCCH formula on the 0/1 outcome.** Cons: it is built for a linear model.

**What I decided.** Your decision: plug-in plus post-lasso.
- Both the penalized fit (`plugin_lasso`) and the post-lasso refit (`plugin_post`) are reported.
- The formula, from the `hdm` source code (R/rlassologit.R):
  - λ0 = (c/2)·√n·Φ⁻¹(1 − γ/(2p)), with c = 1.1 and γ = 0.1/log n
  - λ = λ0/(2n), on glmnet's scale
- On the full primary sample (n = 8,441, p = 225) this gives λ ≈ 0.0122, which is scikit-learn C ≈ 0.0097, and selects 21 features. Inside the outer training folds (about 6,750 rows) it is about 0.0136.
- Notebook 02 checks our solver at this λ against scikit-learn's own solver: the largest coefficient difference is 8e-5, and the optimality-condition gap is 2e-7.
- My fill-in: the refit uses a near-zero ridge (equivalent to scikit-learn C = 1e4) so that perfectly separating features cannot make it fail.

**Basis.**
- **L3–4 §1.3.1, p. 8:** post-lasso is "1. Run Lasso … 2. Select variables … 3. Run OLS on selected." It "avoids shrinkage." Belloni and Chernozhukov show it performs "at least as good as Lasso in terms of rate of convergence but [has] the advantage of a smaller bias."
  - **How this bears on the decision:** it supports it. We refit a logit instead of OLS, because the outcome is 0/1.
- **Chernozhukov, Hansen and Spindler (2016), "hdm", R Journal 8(2), full text and package source.**
  - The paper says only: "For logistic regression the corresponding functions are implemented in an analogous manner, named rlassologit." The formula above is from the code.
  - The default is `post = TRUE`, with c = 1.1 when post-lasso is used and c = 0.5 otherwise.
  - **How this bears on the decision:** it supports the formula. We use c = 1.1 for both reported variants. Using c = 1.1 for the penalized-only variant is my fill-in.
- **Belloni and Chernozhukov (2013), Bernoulli 19(2), arXiv full text.**
  - **What it found:** "OLS post-Lasso estimator performs at least as well as Lasso in terms of the rate of convergence, and has the advantage of a smaller bias." It also holds "even if the Lasso-based model selection 'fails'."
  - **How this bears on the decision:** it supports post-lasso.
  - **Where the setting differs:** linear models, Gaussian design.
- **Belloni, Chernozhukov and Wei (2016)** (penalty formula garbled in the extracted text; quote via fetch tool; spot-check): post-selection estimators were preferred because of "a better finite sample performance."
  - **How this bears on the decision:** it supports it. Their aim is inference on one coefficient, not prediction.

### Lasso variant 3: relaxed lasso

**The problem.** The lasso shrinks every kept coefficient toward zero (L3–4 p. 3). Post-lasso removes all of the shrinkage. When the signal is weak, removing all of it can predict worse than the lasso.

**Options.**
- **Relaxed lasso:** a blend γ·(lasso) + (1−γ)·(post-lasso), with λ and γ chosen together by inner CV. Pros: covers both ends (γ = 1 is the lasso, γ = 0 is post-lasso) and lets the data choose. Cons: one more tuning parameter.
- **Post-lasso only.** Cons: can do badly at low signal (see below).

**What I decided.** Your decision: relaxed lasso.
- My fill-ins, not yet discussed:
  - γ ∈ {0, 0.1, …, 1}
  - blending the linear predictors, which is the same as blending the coefficients
  - the post-lasso part uses the same near-zero-ridge refit as variant 2

**Basis.**
- **Meinshausen (2007), CSDA 52(1), preprint full text.**
  - **What it found:**
    - "many noise variables are selected if the estimator is chosen by cross-validation."
    - Relaxed lasso "produces sparser models with equal or lower prediction loss" (abstract).
    - The pure lasso-then-OLS hybrid "is not adaptive to the signal-to-noise ratio … and is performing very much worse than ordinary Lasso for low signal-to-noise ratios" (§5).
  - **How this bears on the decision:** it supports relaxed over pure post-lasso.
  - **Where the setting differs:** linear models.
  - Meinshausen's own version refits with a smaller penalty; the blend we use is the Hastie et al. version.
- **Hastie, Tibshirani and Tibshirani (2020), Statistical Science 35(4) (quote via fetch tool; spot-check).**
  - **What it found:**
    - "For low SNR levels, we see that the lasso outperforms the more aggressive best subset and forward stepwise methods" (§3.4).
    - "The relaxed lasso provides altogether the top accuracy results" (§3.5).
    - γ is tuned over "10 values … equally spaced from 1 to 0."
  - **How this bears on the decision:** it supports it.
  - **Where the setting differs:** linear-model simulations with n up to 500.

### Elastic net

**The problem.** Many features are near-copies (the combined layer is the union of the 12 channels; R² between versions is 0.5–0.9). The lasso tends to keep one of a correlated group and drop the rest. Elastic net mixes the lasso and ridge penalties so correlated features enter together.

**Options.**
- **Choose the L1 share α and λ together by inner CV over a small α grid.** Pros: the data decide. Cons: more computation.
- **Fix α** (for example 0.5). Pros: cheaper. Cons: arbitrary.

**What I decided.** Elastic net is your decision. These details are my fill-ins, not yet discussed:
- α ∈ {0.1, 0.5, 0.9, 0.95, 1}, chosen with λ by inner-CV log loss
- penalty λ·(α‖b‖₁ + (1−α)/2·‖b‖²), on glmnet's scale

L5 p. 2 writes the ridge part unsquared; we use glmnet's squared form.

**Basis.**
- **L5 p. 2:** elastic net, with λ and the mix chosen by sample splitting or CV. The motivation is collinear regressors.
  - **How this bears on the decision:** it supports it.
- **Zou and Hastie (2005)** (see the data log): elastic net groups correlated features.
- **Friedman, Hastie and Tibshirani (2010), JSS, full text.**
  - **What it found:**
    - The lasso "is somewhat indifferent to very correlated predictors, and will tend to pick one and ignore the rest" (§2).
    - "The elastic net with α = 1 − ε for some small ε > 0 performs much like the lasso, but removes any degeneracies and wild behavior caused by extreme correlations" (§2).
    - α "is often viewed as a higher-level parameter and chosen on more subjective grounds" (§6).
  - **How this bears on the decision:** it supports a small grid that includes values just below 1. There is no formal rule for α.

### Random forest (no boosting)

**The problem.** A forest has several settings. We need to choose which to tune and which to fix.

**Options.**
- **Tune mtry (the number of features tried at each split) and the minimum leaf size by inner CV, with a fixed, large number of trees.** Pros: tunes what matters most. Cons: more computation.
- **Defaults only** (mtry = √p). Pros: cheap; forests do well "out of the box." Cons: no tuning at all.

**What I decided.** A random forest is your decision. These details are my fill-ins, not yet discussed:
- scikit-learn `RandomForestClassifier`
- mtry ∈ {5, 8, 15, 30, 60}, capped at the number of features
- minimum leaf size ∈ {1, 5, 20}
- tuning on inner-CV log loss with 250 trees, and a final forest of 500 trees

**Basis.**
- **L10 pp. 1–2:** bootstrap samples, a random subset of p covariates at each split, deep trees, then averaging. Choose p by sample splitting; p = dim(X)/3 is a common choice.
  - **How this bears on the decision:** it supports tuning mtry.
- **Breiman (2001), Machine Learning 45, technical-report full text.**
  - **What it found:**
    - Forests "do not overfit as more trees are added, but produce a limiting value of the generalization error" (§2.1).
    - Results are "insensitive to the number of features selected to split each node" (§1.2).
  - **How this bears on the decision:** it supports a fixed large number of trees, and expecting a fairly flat mtry curve.
- **Probst, Wright and Boulesteix (2019) (quote via fetch tool; spot-check).**
  - **What it found:**
    - "mtry is most influential both according to the literature and in our own experiments" (§4).
    - "If there are many relevant predictor variables, mtry should be set small" (§2.1.1).
    - "the number of trees cannot be seen as tuning parameter" (§3.1).
  - **How this bears on the decision:** it supports tuning mtry and leaf size and fixing the trees.
  - Using fewer trees in tuning (250) than in the final forest (500) is my speed shortcut. More trees only reduce noise.
- **Athey and Imbens (2019) (quote via fetch tool):** forests "require relatively little tuning and have great performance out-of-the-box" (§3.2). This qualifies the tuning: the defaults would probably do about as well.

### Boosted trees

**The problem.** Boosting adds small trees one at a time, each fitting what the previous ones missed (L10 pp. 4–6). The course tunes the tree size M and the number of trees J (HW3). Modern implementations add a learning rate, which shrinks each new tree, and subsampling.

**Options.**
- **LightGBM** (installed), with a fixed small learning rate, the number of trees set by early stopping on the inner validation villages, and tree size tuned. Pros: fast; matches the literature's advice. Cons: a learning rate goes beyond the course.
- **The course's hand-written boosting** (trees with M leaves fit to residuals, J trees, no learning rate). Pros: exactly as taught. Cons: slow, and squared loss instead of log loss.

**What I decided.** Boosting is your decision. These details are my fill-ins, not yet discussed:
- LightGBM
- learning rate 0.05
- num_leaves ∈ {4, 8, 16, 32}, by inner-CV log loss
- number of trees by early stopping (100 rounds) on each inner validation fold, with the final model using the median best iteration
- row and feature subsampling of 0.8
- other settings at LightGBM's defaults

**Basis.**
- **L10 pp. 4–6:** boosting reduces bias with shallow trees; the number of leaves M is the tuning parameter.
  - **How this bears on the decision:** it supports tuning tree size.
- **Friedman (2001), Annals of Statistics 29(5), preprint full text.**
  - **What it found:**
    - "Decreasing the value of ν increases the best value for M" (§5; ν is the learning rate, M the number of trees).
    - Smaller ν gives "higher accuracy, with a diminishing return for ν < 0.125" (Table 1).
    - Trees with 2 leaves had errors "23.2% larger" than the best, against 2–4% for 6 to 21 leaves (§7).
    - "it is unlikely that large trees would ever be necessary."
  - **How this bears on the decision:** it supports a small fixed learning rate, with the number of trees tuned, and a small grid of moderate tree sizes. Our grid starts at 4 leaves.
- **Friedman (2002), CSDA 38(4), full text.**
  - **What it found:** the best subsampling fraction is "approximately 40%" at n = 500 and "closer to 60%" at n = 5,000. Randomization "is most effective for small samples."
  - **How this bears on the decision:** it qualifies it. Subsampling helps less at our size; we use 0.8.
- **Ke et al. (2017), NeurIPS, full text.** LightGBM uses a "leaf-wise tree growth strategy," and the experiments run "until convergence by using early stopping" (§5.2).
  - **How this bears on the decision:** it supports num_leaves as the size control and early stopping.
- **Chen and Guestrin (2016), KDD (quote via fetch tool):** column subsampling "prevents over-fitting even more so than the traditional row sub-sampling."
  - **How this bears on the decision:** it supports feature subsampling when features are correlated.

### Baselines

**The problem.** A score means little on its own. We need reference points.

**What I decided.** My fill-in, not yet discussed: two baselines.
- The training-fold base rate (every household gets the training take-up rate). Its Brier score is about 0.175 × 0.825 ≈ 0.144.
- A near-unpenalized logit on B1.

**What the base rate is.** It is the simplest possible prediction: every held-out household gets the same probability, equal to the share of households that took up microfinance in the training villages.
- In each outer fold, about 34 villages are training data, and around 17.5% of their households took up. Every household in the 8–9 held-out villages is then predicted 0.175, whatever its features.
- It uses no information about the household. It is computed from training rows only, like every other model.
- **Why its Brier score is about 0.144.** The Brier score averages (actual − predicted)².
  - The 17.5% who took up are each off by 1 − 0.175 = 0.825.
  - The 82.5% who did not are each off by 0.175.
  - So the score is 0.175 × 0.825² + 0.825 × 0.175² = 0.175 × 0.825 ≈ 0.144.
- In the surveyed-only file, take-up is 19%, so the base rate scores about 0.154 there.
- A model that has learned something useful must score below it. The percentage improvement over it, (base − model) / base, is how "how much better than knowing nothing" is reported. For example, 0.1410 against 0.1445 is about 2.4%.
- **Its AUC is not meaningful.** It ranks no one, because the prediction is identical within a fold, so its AUC should be 0.5. The pooled value (0.47) only reflects the rate differing slightly between folds.

**Basis.**
- **Mullainathan and Spiess (2017), Table 1:** OLS is the reference against which lasso, trees and forests are compared.
- No paper prescribes the base rate. It is the standard no-information reference.

### Standardizing and other steps inside the folds

**What I decided.** This was decided at the data stage (README rule): features are standardized inside each training fold. This includes each inner fold, so no held-out row influences its own scaling.
- My fill-in, not yet discussed: features that are constant in a training set are dropped there (for example `surveyed` in the surveyed-only file).
- Trees use unscaled features.

**Basis.**
- **L3–4 p. 3:** lasso "is sensitive to the scaling of covariates," so "standartize all covariates so that [mean 0 and variance 1] before estimation."
- **ESL §7.10, p. 246:** samples "must be 'left out' before any selection or filtering steps."
- Both support doing this inside the folds.

### How models and blocks are compared

**The problem.** With 5 outer folds of about 8–9 villages, scores move from fold to fold. We need to say whether one model or block is better.

**What I decided.** My fill-in, not yet discussed:
- **The headline score** uses all out-of-fold predictions pooled: every household predicted once, while its fold was held out. With repeats, it is averaged over repeats.
- **Fold by fold**, the change in Brier score between two models or blocks is computed on the same held-out fold. It is reported as a mean, a range, and a count of the folds where it improved.
- No p-values or confidence intervals are reported.

**Basis.**
- **Bengio and Grandvalet (2004), JMLR 5, full text.**
  - **What it found:**
    - "there exists no universal… unbiased estimator of the variance of K-fold cross-validation."
    - Naive estimators "grossly underestimate variance" (p. 1089).
    - A paired difference on the same splits "avoids the additional variability due to train/test splits" (p. 1094).
  - **How this bears on the decision:** it supports paired, same-fold comparisons, and no significance tests.
- **Bates, Hastie and Tibshirani (2024).** Naive intervals ignore the correlation between folds, "so the usual estimate of variance is too small" (p. 1).
- **Nadeau and Bengio (1999), NIPS, full text.** "tests based on the t-test or resampled t-test are liberal." Their corrected resampled t-test could be added later.
- These were derived for independent rows. With 43 villages, the problem is likely worse.

### Which features matter (feature importance)

**The problem.** After fitting, we want statements like "leader proximity matters more than rooms." Our features come in near-copies, the same measure on the combined layer and on 12 channels, and that breaks the usual tools:
- The lasso keeps one copy and drops the others, and which one it keeps can flip between samples.
- Forest importance scores are spread across and inflated by correlated copies.

**Options.**
- **Block gains.** How much the held-out score improves when a whole block is added. Pros: comes free from the nested blocks; the copies don't matter because whole blocks enter at once. Cons: only block-level answers, which depend on the order of blocks.
- **Selection frequency.** How often each feature, and each block, is kept across outer folds and repeats, or across many half-samples (stability selection). Pros: separates stable picks from coin-flips. Cons: says nothing about size; for one of a pair of copies, a low frequency can still mean the pair matters.
- **Block permutation.** On held-out villages, shuffle a whole block at once and measure how much the score worsens. Pros: works for every model and avoids the near-copy inflation. Cons: more computation; it shows what the fitted model relies on, not what drives take-up.
- **SHAP values by block** for the forest and boosting. Pros: per-household detail. Cons: splits credit among copies unless summed by block.

**What I decided.** **FLAGGED**, at your request. Only block gains are built (notebook 06), because they follow directly from the nested blocks you chose. Nothing else is built until you decide.

**Basis.**
- **Mullainathan and Spiess (2017), pp. 96–98.**
  - **What it found:**
    - They refit the lasso on different subsamples: "a variable used in one partition may be unused in another. In fact, there are few stable patterns overall."
    - With correlated variables the choice "can effectively come down to the flip of a coin" (p. 98).
  - **How this bears on the decision:** it supports looking at frequency or blocks, not one lasso's list.
- **L3–4 p. 7:** finding the true non-zero coefficients needs conditions "much stronger" than predicting well.
- **Meinshausen and Bühlmann (2010), JRSS-B 72(4) (quote via fetch tool; spot-check).**
  - **What it found:**
    - Stability selection refits on subsamples "of size ⌊n/2⌋, drawn without replacement" (§2.1).
    - Results "vary surprisingly little" for thresholds between about 0.6 and 0.9.
    - With correlated predictors the lasso "is not able to correctly identify the first two variables as the truly important ones" (§3.2).
  - **How this bears on the decision:** it supports selection frequency over one fit. Subsampling would have to be by village here.
- **Strobl et al. (2008), BMC Bioinformatics 9: 307** (see the data log): plain permutation importance is inflated for correlated predictors. Conditional permutation, or permuting correlated blocks together, fixes this.
  - **How this bears on the decision:** it supports block permutation over per-feature importance.
- **Not read:** SHAP papers. No paper was read on SHAP with correlated features.

### Solver for the penalized logits

**The problem.** scikit-learn's only elastic-net logit solver (`saga`) took 2–10 seconds per fit here, and nested CV needs thousands of fits. Installing a faster package was blocked by the permissions in this session.

**What I decided.** My fill-in, not yet discussed:
- A short solver in `models.py` (`fit_logit`), with scipy's L-BFGS-B and the coefficients split into positive and negative parts.
- It minimizes the same objective as glmnet and is used for the lasso, the elastic net and the refits.
- It matched scikit-learn's liblinear lasso to within about 1e-4 in every coefficient.
- Notebook 02 rechecks this, along with the optimality conditions, at the plug-in λ.

**Basis.** No literature; this is a computational choice. The objective is the glmnet one (Friedman, Hastie and Tibshirani 2010, §2–3).

## Interpreting the results (for discussion, not decided)

**What we found.** As last run (village folds, 1 repeat):
- The best models are about 2.4% better than the base rate on the Brier score: 0.1410 against 0.1445.
- Household covariates and caste give most of that.
- Own network position adds about 0.001.
- Leader relations add nothing.
- In the surveyed-only file, the network blocks stop helping.

**Is this a problem for the project?** The literature treats weak individual-level predictability as a finding in its own right, provided the design is careful and the comparison is against a stated baseline. Possible framings, with sources (quotes and pages in `methods_literature_notes.md`):
- **Microcredit take-up is known to be hard to predict.**
  - Banerjee, Karlan and Zinman (2015, p. 2): "It is difficult to predict microcredit use even with a rich set of baseline characteristics of potential borrowers."
  - Their key takeaway 2 (p. 3) attributes this to "the likely importance of unobserved heterogeneity in borrowing and lending decisions."
  - The models behind this are all in-sample: fit and scored on the same households, with no held-out data.
    - Mexico: "we fail to predict loan take-up in our data (the adjusted R2 is only 4.1 percent in the entire endline)" (Angelucci, Karlan and Zinman 2015, p. 161).
    - Morocco: pseudo R² 0.15–0.28 for a borrowing score, with take-up only 17% among "high probability" households against 13% overall. This "underscores how difficult it is to predict who will take up microcredit" (Crépon et al. 2015, p. 126).
    - Ethiopia is a partial counterpoint: "a number of variables are very strong predictors of borrowing" (Tarozzi et al. 2015, p. 69), though no R² is given.
  - Our 2.4% is out-of-sample on new villages, which is stricter than Mexico's in-sample 4.1%.
- **Rich data and flexible methods often barely beat a simple benchmark.**
  - Salganik et al. (2020): "only slightly better than those from a simple benchmark model."
  - Their metric for binary outcomes is our improvement over the base rate (about 0.05 for them, against about 0.024 for us).
  - Lundberg et al. (2024): when model class barely matters, the limit is likely "irreducible error," which "cannot be reduced by a new learning procedure."
- **Network position predicts aggregates better than individuals.**
  - BCDJ's own predictive results are village-level (Table 3, R² 0.41–0.53 for village take-up), and they find "no 'endorsement' effects."
  - Blumenstock, Cadamuro and On (2015): district wealth r = 0.917, against individual wealth r = 0.68.
- **Apparent network signal is often shared traits.**
  - Aral, Muchnik and Sundararajan (2009): homophily "explains >50% of the perceived behavioral contagion."
  - Óskarsdóttir et al. (2019, Table 4): network-position features added nothing (random-forest AUC 0.9227 to 0.9224) once individual behavior was in.
- **Judge against the baseline and the likely ceiling.** Hofman, Sharma and Watts (2017): "where the theoretical limit is low… expectations for what can be explained should be reduced accordingly."

**Checks to run before concluding** (not run yet):
- household-level folds (`MF_SPLIT=household`), to see whether the network signal is village-level
- repeats (`MF_REPEATS=5`), to see whether the 0.001 network gain survives other village groupings

## Assumptions

- **Households are exchangeable within a fold.** Nothing about the village enters the model except through household and network features (data log, "Village identity").
- **Village grouping is the main dependence.** Households in different villages are treated as independent. Overlapping kin ties across villages are not in the data.
- **The take-up snapshot is the outcome as defined in the data log:** ever took up, with no timing.
- **The outer-fold score estimates performance for a new set of villages like these 43**, under the current SPLIT = village. It is not the performance of the final fitted model, and not performance in other regions (Bates, Hastie and Tibshirani 2024, p. 1).

## Suggested by the literature, for discussion (not decided)

- **Corrected resampled t-test** (Nadeau and Bengio 1999) or a village bootstrap for fold differences, treated as approximate.
- **Adaptive lasso** with ridge-based weights (Zou 2006, JASA 101: §3.5, "β̂(ridge)" when collinearity is a concern). It targets consistent selection, which needs fixed p and growing n.
- **Stability selection by village half-samples** for "which features matter" (Meinshausen and Bühlmann 2010), if you pick selection frequency.
- **The Hand (2009) critique of AUC** was mentioned by a reader but not read.

## Deferred for later

- Double lasso, a focal leader variable, and causal methods (data log).
- Group lasso for the category variables and the channel groups (data log).
- Feature importance beyond block gains (flagged above).
- More repeats, once the split rule is decided.

## Open questions

- **Folds by village or by household,** the number of repeats, and whether to add a held-out test set (flagged).
- **How to describe which features matter** (flagged).
- **Whether the hdm plug-in formula** (λ0/(2n) on glmnet's scale) is right as read from the package source. Spot-check R/rlassologit.R.
- **Whether the forest and boosting grids** are wide enough. Check whether the chosen values sit at the edge of a grid (notebooks 04 and 05 print the choices).

## Small details I filled in, for your review

- Survey flags in B1.
- **Evaluation defaults** (while flagged): nested CV, with 5 outer and 5 inner folds of villages; folds balanced on village take-up; 1 repeat; seed 20261203; outer folds shared across models and samples.
- Log loss for inner tuning of the forest and boosting, and probabilities clipped to [1e-6, 1 − 1e-6] in log loss.
- **Lasso path:** 30 λ values over a 1000-fold range.
- **Relaxed-lasso γ grid:** {0, 0.1, …, 1}. The blend is applied to the linear predictor.
- **Plug-in:** c = 1.1 for both the penalized and the post-lasso variants. Refits use a near-zero ridge (C = 1e4).
- **Elastic net:** α grid {0.1, 0.5, 0.9, 0.95, 1}.
- **Forest:** mtry {5, 8, 15, 30, 60}; minimum leaf {1, 5, 20}; 250 trees in tuning, 500 in the final forest.
- **Boosting:** LightGBM; learning rate 0.05; num_leaves {4, 8, 16, 32}; early stopping after 100 rounds; the median best iteration; subsampling 0.8.
- **Baselines:** base rate, and a near-unpenalized logit on B1.
- **Comparison:** the headline score uses pooled out-of-fold predictions; fold differences are descriptive only.
- Constant columns are dropped inside training sets.
- **Solver:** our own L-BFGS-B, because the faster package could not be installed.

## References

Course notes, all in `lecture notes/`: Lectures 3–4 (Lasso and variations), Lecture 5 (Other penalization methods), Lecture 6 (Non-linear models), Lecture 9 (Partitioning-based methods), Lecture 10 (Bagging, random forest, and boosting).

- Athey, S., Imbens, G. W. (2019). Machine Learning Methods That Economists Should Know About. Annual Review of Economics 11. arXiv 1903.10075, read through a fetch tool.
- Bates, S., Hastie, T., Tibshirani, R. (2024). Cross-validation: what does it estimate and how well does it do it? JASA. arXiv 2104.00673, full text.
- Belloni, A., Chernozhukov, V. (2013). Least squares after model selection in high-dimensional sparse models. Bernoulli 19(2): 521–547. arXiv 1001.0188, full text.
- Belloni, A., Chernozhukov, V., Wei, Y. (2016). Post-selection inference for generalized linear models with many controls. JBES 34(4): 606–619. arXiv 1304.3969, full text; formula quotes through a fetch tool.
- Bengio, Y., Grandvalet, Y. (2004). No unbiased estimator of the variance of K-fold cross-validation. JMLR 5: 1089–1105. Full text.
- Breiman, L. (2001). Random Forests. Machine Learning 45(1): 5–32. Technical-report version, full text.
- Cawley, G. C., Talbot, N. L. C. (2010). On over-fitting in model selection and subsequent selection bias in performance evaluation. JMLR 11: 2079–2107. Full text.
- Chen, T., Guestrin, C. (2016). XGBoost: A scalable tree boosting system. KDD. arXiv 1603.02754, read through a fetch tool.
- Chernozhukov, V., Hansen, C., Spindler, M. (2016). hdm: High-Dimensional Metrics. R Journal 8(2). arXiv 1608.00354, full text, plus package source github.com/cran/hdm.
- Friedman, J. H. (2001). Greedy function approximation: a gradient boosting machine. Annals of Statistics 29(5): 1189–1232. 1999 preprint, full text.
- Friedman, J. H. (2002). Stochastic gradient boosting. CSDA 38(4): 367–378. Full text.
- Friedman, J., Hastie, T., Tibshirani, R. (2010). Regularization paths for generalized linear models via coordinate descent. Journal of Statistical Software 33(1): 1–22. Full text.
- Gneiting, T., Raftery, A. E. (2007). Strictly proper scoring rules, prediction, and estimation. JASA 102: 359–378. Full text.
- Hastie, T., Tibshirani, R., Friedman, J. (2009). The Elements of Statistical Learning, 2nd ed., §7.10. Full text of the section.
- Hastie, T., Tibshirani, R., Tibshirani, R. (2020). Best subset, forward stepwise or lasso? Statistical Science 35(4). arXiv 1707.08692, read through a fetch tool.
- Ke, G. et al. (2017). LightGBM: A highly efficient gradient boosting decision tree. NeurIPS 30. Full text.
- Kohavi, R. (1995). A study of cross-validation and bootstrap for accuracy estimation and model selection. IJCAI: 1137–1143. Full text.
- Meinshausen, N. (2007). Relaxed Lasso. CSDA 52(1): 374–393. 2006 preprint, full text.
- Meinshausen, N., Bühlmann, P. (2010). Stability selection. JRSS-B 72(4): 417–473. arXiv 0809.2932, read through a fetch tool.
- Mullainathan, S., Spiess, J. (2017). Machine Learning: An Applied Econometric Approach. Journal of Economic Perspectives 31(2): 87–106. Full text.
- Nadeau, C., Bengio, Y. (1999). Inference for the generalization error. NIPS 12: 307–313. Full text.
- Probst, P., Wright, M. N., Boulesteix, A.-L. (2019). Hyperparameters and tuning strategies for random forest. WIREs Data Mining and Knowledge Discovery 9(3): e1301. arXiv 1804.03515, read through a fetch tool.
- Roberts, D. R. et al. (2017). Cross-validation strategies for data with temporal, spatial, hierarchical, or phylogenetic structure. Ecography 40(8): 913–929. Abstract only.
- Varma, S., Simon, R. (2006). Bias in error estimation when using cross-validation for model selection. BMC Bioinformatics 7: 91. Full text, quotes through a fetch tool.
- Zou, H. (2006). The adaptive lasso and its oracle properties. JASA 101(476): 1418–1429. Full text.
- Angelucci, M., Karlan, D., Zinman, J. (2015). Microcredit Impacts: Evidence from a Randomized Microcredit Program Placement Experiment by Compartamos Banco. AEJ: Applied 7(1): 151–182. Full text, published version.
- Crépon, B., Devoto, F., Duflo, E., Parienté, W. (2015). Estimating the Impact of Microcredit on Those Who Take It Up: Evidence from a Randomized Experiment in Morocco. AEJ: Applied 7(1): 123–150. Full text, published version and online appendix.
- Tarozzi, A., Desai, J., Johnson, K. (2015). The Impacts of Microcredit: Evidence from Ethiopia. AEJ: Applied 7(1): 54–89. Full text, published version.
- Aral, S., Muchnik, L., Sundararajan, A. (2009). Distinguishing influence-based contagion from homophily-driven diffusion in dynamic networks. PNAS 106(51): 21544–21549. Full text.
- Banerjee, A., Duflo, E., Glennerster, R., Kinnan, C. (2015). The Miracle of Microfinance? Evidence from a Randomized Evaluation. AEJ: Applied 7(1). NBER WP 18950 (2013), full text of the working paper.
- Banerjee, A., Karlan, D., Zinman, J. (2015). Six Randomized Evaluations of Microcredit: Introduction and Further Steps. AEJ: Applied 7(1): 1–21. Full text, published version.
- Beaman, L., BenYishay, A., Magruder, J., Mobarak, A. M. (2021). Can Network Theory-Based Targeting Increase Technology Adoption? AER 111(6). NBER WP 24912 (2018), full text of the working paper.
- Blumenstock, J., Cadamuro, G., On, R. (2015). Predicting poverty and wealth from mobile phone metadata. Science 350: 1073–1076. Full text.
- Hofman, J. M., Sharma, A., Watts, D. J. (2017). Prediction and explanation in social systems. Science 355: 486–488. Full text.
- Khan, M. R., Blumenstock, J. E. (2016). Predictors without Borders: Behavioral Modeling of Product Adoption in Three Developing Countries. KDD. Full text.
- Lundberg, I. et al. (2024). The origins of unpredictability in life outcome prediction tasks. PNAS 121(24): e2322973121. Full text.
- Martin, T., Hofman, J. M., Sharma, A., Anderson, A., Watts, D. J. (2016). Exploring limits to prediction in complex social systems. WWW. arXiv 1602.01013, full text.
- Óskarsdóttir, M. et al. (2019). The value of big data for credit scoring: Enhancing financial inclusion using mobile phone data and social network analytics. Applied Soft Computing 74: 26–39. arXiv 2002.09931, full text.
- Salganik, M. J. et al. (2020). Measuring the predictability of life outcomes with a scientific mass collaboration. PNAS 117(15): 8398–8403. Full text.
- Also cited from the data log: Strobl et al. (2008); Zou and Hastie (2005).

Not read: Malley et al. (2012), probability machines (blocked); Hand (2009) on AUC; any SHAP paper.
