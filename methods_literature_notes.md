# Methods Literature Notes

What each source used in `methodology_decision_log.md` says, with quotes and where to find them. The data-stage papers are in `literature_notes.md`.

Access levels:
- **Full text:** read in full, quotes taken from the text.
- **Fetch tool:** read through a web tool that returns short quotes (125 characters or less) which could not be checked against the PDF. Spot-check these before citing them in the paper.
- **Abstract only:** the full text could not be reached.

Some PDFs were text-extracted by script, so ligatures dropped out ("efficient" may show as "ecient"). The words quoted are the papers' own.

## Course lecture notes (`lecture notes/`)

Access: full text, read directly. Page numbers are PDF pages.

- **Lectures 3–4 (Lasso and variations):**
  - Lasso, with standardization "before estimation" (p. 3).
  - Choosing λ (pp. 5–6). Sample splitting with m ≈ 2n/3. K-fold CV, "typically K = 5, 10," choosing λ that minimizes the summed fold error. The BRT and BCCH plug-in rules.
  - "the first two methods are very good at out-of-sample prediction but very bad at variable selection" (p. 5).
  - Lasso can be consistent while not finding the zeros, which "has implications on interpretation of the coefficients… and inference" (p. 7).
  - Post-lasso (§1.3.1, p. 8).
  - "Lasso, as well as other ML methods, targets prediction rather then learning about specific model parameters" (p. 9). No confidence intervals after lasso (p. 9).
- **Lecture 5:**
  - Ridge (pp. 1–2).
  - Elastic net λ(l‖b‖₁ + (1−l)‖b‖₂), with λ and l chosen by sample splitting or CV, motivated by collinearity (p. 2).
- **Lecture 6:**
  - A binary outcome modelled as linear can give x′β < 0 or > 1 (p. 1).
  - The logit log-likelihood (Example 1, pp. 5–6).
  - "l1-penalized Logit estimator … implemented in most standard packages" (§1.5, p. 7).
- **Lecture 9:** classification trees split on Gini impurity. Tree size is tuned by cost-complexity pruning with CV (pp. 3–4).
- **Lecture 10:**
  - Random forest: bootstrap, a random subset of p covariates per split, deep trees, averaging. p is chosen by sample splitting, with p = dim(X)/3 common (pp. 1–2).
  - Boosting: forward stagewise fitting of residuals, with the number of leaves M as the tuning parameter. Bagging reduces variance and boosting reduces bias (pp. 4–6).
  - Homework: train/test comparison, CV for the forest's p and boosting's M (p. 7).
- **HW3 notebook** (`assignments/econhomeassngment3.ipynb`): hand-written boosting with `max_leaf_nodes = M` and J trees, (M, J) tuned by 5-fold CV, with no learning rate.

## Evaluation design

### Varma and Simon (2006)
Bias in error estimation when using cross-validation for model selection. BMC Bioinformatics 7: 91. https://pmc.ncbi.nlm.nih.gov/articles/PMC1397873/

**Access:** full text through Europe PMC; quotes via the fetch tool. The article has no page numbers.

**Setting:** simulated microarrays (n = 40, p = 6,000), many with no signal (true error 50%), with shrunken centroids and SVMs tuned by 10-fold CV or leave-one-out.

**Findings:**
- "For SVM with optimal parameters the estimated error rate was less than 30% on 38% of 'null' data-sets."
- "the CV error estimate on the training set averages 37.8% for the optimized Shrunken Centroid classifier."
- "A nested CV procedure provides an almost unbiased estimate of the true error"; "a slight overestimate of the true error (54.2% compared to 50.0%)."

**Bears on:** nested CV. With p much larger than n the bias is exaggerated compared with ours.

### Cawley and Talbot (2010)
On over-fitting in model selection and subsequent selection bias in performance evaluation. JMLR 11: 2079–2107. https://www.jmlr.org/papers/volume11/cawley10a/cawley10a.pdf

**Access:** full text.

**Setting:** kernel ridge, kernel logistic and Gaussian-process classifiers on 13 benchmarks, 100 resamples each.

**Findings:**
- "model selection must be treated as an integral part of the model fitting process and performed afresh every time a model is fitted" (p. 2080).
- The bias is "often of comparable magnitude to differences in performance between learning algorithms" (p. 2079).
- Tuning outside the loop "clearly exhibits a consistently optimistic bias" on all 13 benchmarks, even with two hyperparameters (pp. 2102–3, Table 8).
- With "five or less" folds, the tuning criterion has high variance (p. 2101).
- The split-sample estimator "may have a high variance" (p. 2088).

**Bears on:** nested CV, and a single test set.

### Hastie, Tibshirani and Friedman, ESL 2nd ed., §7.10
https://hastie.su.domains/ElemStatLearn/

**Access:** full text of §7.10.

**Findings:**
- With N = 50, p = 5,000 and pure noise, screening before CV gave an "average CV error rate was 3%. This is far lower than the true error rate of 50%" (p. 245).
- "cross-validation must be applied to the entire sequence of modeling steps… samples must be 'left out' before any selection or filtering steps" (p. 246).
- "five- or tenfold cross-validation are recommended as a good compromise" (p. 243).

**Bears on:** keeping every step inside the folds; 5 folds.

### Bates, Hastie and Tibshirani (2024)
Cross-validation: what does it estimate and how well does it do it? JASA. arXiv 2104.00673v4.

**Access:** full preprint.

**Findings:**
- CV estimates "the average prediction error of models fit on other unseen training sets" (p. 1).
- Naive intervals ignore the correlation between folds, "so the usual estimate of variance is too small" (p. 1). Nominal 10% miscoverage became 31% (§1.1).
- "even in the mundane linear model with n/p = 10, the miscoverage rate of standard CV was about 50% larger than the nominal rate" (p. 20).
- "the number of folds has little impact" (p. 16).
- Their "nested CV" is a method for the variance of CV, not tuning inside scoring.

**Bears on:** what the score means; no naive standard errors; number of folds.

### Roberts et al. (2017)
Cross-validation strategies for data with temporal, spatial, hierarchical, or phylogenetic structure. Ecography 40(8): 913–929. doi 10.1111/ecog.02881. Abstract via https://hero.epa.gov/reference/5064786/

**Access:** abstract only. These were tried and failed: the CSIC copy, the Wiley accepted manuscript, the WSL PDF, ResearchGate, Unpaywall, Semantic Scholar and the Wayback Machine.

**Findings (abstract):**
- Ignoring hierarchical "(random effects)" structure results "in serious underestimation of predictive error."
- Structured data "provides ample opportunity for overfitting with non-causal predictors."
- Block CV is recommended "wherever dependence structures exist… even if no correlation structure is visible in the fitted model residuals."
- Blocking "may also unwittingly induce extrapolations… thus overestimating interpolation errors."

**Bears on:** village versus household folds. Setting: ecology.

### Bengio and Grandvalet (2004)
No unbiased estimator of the variance of K-fold cross-validation. JMLR 5: 1089–1105.

**Access:** full text.

**Findings:**
- "there exists no universal… unbiased estimator of the variance of K-fold cross-validation." Naive estimators "grossly underestimate variance" (p. 1089).
- The bias is "of the order of the variance itself," so significance of CV differences "should be treated with much caution" (p. 1104).
- A paired difference on the same splits "avoids the additional variability due to train/test splits" (p. 1094).

**Bears on:** paired, same-fold comparisons with no significance tests.

### Nadeau and Bengio (1999)
Inference for the generalization error. NIPS 12: 307–313.

**Access:** full text of the NIPS version.

**Findings:**
- "tests based on the t-test or resampled t-test are liberal" (p. 6).
- The "corrected resampled t-test" can be computed "without any additional cost to the usual K-fold cross-validation estimates" (p. 7).

**Bears on:** a possible later correction. Setting: independent rows.

### Kohavi (1995)
A study of cross-validation and bootstrap for accuracy estimation and model selection. IJCAI: 1137–1143. https://ai.stanford.edu/~ronnyk/accEst.pdf

**Access:** full text.

**Findings:** "We recommend using stratified tenfold cross-validation for model selection"; stratification is "generally a better scheme"; "repeated runs may be a better approach" (final page).

**Bears on:** stratified folds and repeats. Setting: C4.5 and naive Bayes on UCI data.

### Gneiting and Raftery (2007)
Strictly proper scoring rules, prediction, and estimation. JASA 102: 359–378.

**Access:** full text.

**Findings:**
- Proper scoring rules "encourage the forecaster to make careful assessments and to be honest." The aim is to "maximize the sharpness of the predictive distributions subject to calibration" (p. 359).
- The Brier score (Example 1) and the log score (Example 3) are strictly proper. The log score "has been criticized for its unboundedness" (p. 363).
- The zero-one score is "neither differentiable nor strictly convex" (p. 363). The reader inferred that it is therefore proper but not strictly proper.
- Scores are "directly comparable if they refer to exactly the same set of forecast situations" (p. 362).

**Bears on:** the metric; scoring every model on the same households. It does not discuss AUC.

## Lasso and penalized logit

### Friedman, Hastie and Tibshirani (2010)
Regularization paths for generalized linear models via coordinate descent. Journal of Statistical Software 33(1): 1–22.

**Access:** full text.

**Findings:**
- The lasso "is somewhat indifferent to very correlated predictors, and will tend to pick one and ignore the rest" (§2).
- "The elastic net with α = 1 − ε for some small ε > 0 performs much like the lasso, but removes any degeneracies and wild behavior caused by extreme correlations" (§2).
- "For logistic regression, we sometimes use the binomial deviance rather than misclassification error" (§6).
- "We often use the 'one-standard-error' rule … errs on the side of parsimony" (§6). Fig. 2 marks "the largest value of lambda such that the error is within one standard-error of the minimum."
- α "is often viewed as a higher-level parameter and chosen on more subjective grounds" (§6).

**Bears on:** the 1-SE rule; tuning on deviance; the elastic-net α grid.

### Belloni, Chernozhukov and Wei (2016)
Post-selection inference for generalized linear models with many controls. JBES 34(4): 606–619. arXiv 1304.3969v3.

**Access:** full text. The penalty formula and the Sec. 2 quote came via the fetch tool.

**Setting:** inference on one coefficient in a logit with many controls.

**Findings:**
- The penalty in Tables 1–2 is "λ1 = 1.1/2 √n Φ⁻¹(1−0.05/{n∨p log n})" (fetch tool; the extracted text is garbled).
- Post-selection estimators were preferred because of "a better finite sample performance" (Sec. 2; fetch tool).
- "cross validation typically underpenalize to reduce bias … but tends to select a substantial larger number of variables" (Remark 2.3).

**Bears on:** the plug-in penalty and post-lasso. Their goal is inference, not prediction.

### Chernozhukov, Hansen and Spindler (2016)
hdm: High-Dimensional Metrics. R Journal 8(2). arXiv 1608.00354. Package source: github.com/cran/hdm, R/rlassologit.R.

**Access:** full text, plus the source code.

**Findings:**
- The paper says only: "For logistic regression the corresponding functions are implemented in an analogous manner, named rlassologit."
- Linear rlasso: λ = 2c√n σ̂ Φ⁻¹(1−γ/(2p)), with "c=1.1 by default for the Post-Lasso method and c=.5 for the Lasso method" (fetch tool).
- The logit defaults in the code:
  - `penalty = list(lambda = NULL, c = 1.1, gamma = 0.1/log(n))`, with c = 0.5 if `post = FALSE`
  - `lambda0 <- penalty$c/2 * sqrt(n) * qnorm(1 - penalty$gamma/(2 * p))`
  - `lambda <- lambda0/(2 * n)`, passed to glmnet
  - `post = TRUE` by default

**Bears on:** the plug-in λ used in `models.plugin_lambda_logit`.

### Belloni and Chernozhukov (2013)
Least squares after model selection in high-dimensional sparse models. Bernoulli 19(2): 521–547. arXiv 1001.0188.

**Access:** full text.

**Findings:**
- "OLS post-Lasso estimator performs at least as well as Lasso in terms of the rate of convergence, and has the advantage of a smaller bias" (abstract).
- This holds "even if the Lasso-based model selection 'fails' in the sense of missing some components."
- "For very low signal levels, all estimators perform similarly." At intermediate signal, post-lasso "significantly outperform[s]" the lasso (Fig. 1 discussion).

**Bears on:** post-lasso. Setting: linear model, Gaussian design.

### Meinshausen (2007)
Relaxed Lasso. CSDA 52(1): 374–393.

**Access:** full text of the December 2006 preprint.

**Findings:**
- "many noise variables are selected if the estimator is chosen by cross-validation." Relaxed lasso "produces sparser models with equal or lower prediction loss" (abstract).
- The lasso–OLS hybrid "is not adaptive to the signal-to-noise ratio … and is performing very much worse than ordinary Lasso for low signal-to-noise ratios" (§5).
- "a value of K between 5 and 10 is recommended" (§3.4).

**Bears on:** relaxed lasso over pure post-lasso.

### Hastie, Tibshirani and Tibshirani (2020)
Best subset, forward stepwise or lasso? Statistical Science 35(4). arXiv 1707.08692.

**Access:** fetch tool.

**Setting:** linear-model simulations, n up to 500, predictor correlation 0 to 0.7.

**Findings:**
- "For low SNR levels, we see that the lasso outperforms the more aggressive best subset and forward stepwise methods" (§3.4).
- "The relaxed lasso provides altogether the top accuracy results" (§3.5).
- γ is tuned over "10 values … equally spaced from 1 to 0."

**Bears on:** relaxed lasso and its γ grid.

### Zou (2006)
The adaptive lasso and its oracle properties. JASA 101(476): 1418–1429.

**Access:** full text.

**Findings:**
- "there exist certain scenarios where the lasso is inconsistent for variable selection." The adaptive lasso "enjoys the oracle properties" (abstract).
- Logit version with weights 1/|β̂|^γ (§4).
- "We suggest using β̂(ols) unless collinearity is a concern, in which case we can try β̂(ridge)" (§3.5).
- γ is chosen from {0.5, 1, 2} by two-dimensional CV (§5).

**Bears on:** a not-chosen option (listed for discussion). Its theory assumes fixed p.

### Meinshausen and Bühlmann (2010)
Stability selection. JRSS-B 72(4): 417–473. arXiv 0809.2932.

**Access:** fetch tool.

**Findings:**
- Subsamples are "of size ⌊n/2⌋, drawn without replacement" (§2.1).
- The error bound is E(V) ≤ q²/((2π_thr − 1)p). Results "vary surprisingly little" for π_thr in about (0.6, 0.9) (Thm 1).
- With correlated predictors the lasso "is not able to correctly identify the first two variables as the truly important ones" (§3.2).

**Bears on:** feature importance (flagged).

## Trees

### Breiman (2001)
Random Forests. Machine Learning 45(1): 5–32.

**Access:** full text of the January 2001 technical report.

**Findings:**
- Forests "do not overfit as more trees are added, but produce a limiting value of the generalization error" (§2.1).
- Results are "insensitive to the number of features selected to split each node" (§1.2).
- F = 1 and F = int(log₂M + 1) were tried (§4).

**Bears on:** a fixed large number of trees; expecting a flat mtry curve.

### Probst, Wright and Boulesteix (2019)
Hyperparameters and tuning strategies for random forest. WIREs DMKD 9(3): e1301. arXiv 1804.03515.

**Access:** fetch tool.

**Findings:**
- "mtry is most influential both according to the literature and in our own experiments" (§4).
- "If there are many relevant predictor variables, mtry should be set small" (§2.1.1). The default is √p for classification.
- Node size "default value is 1 for classification" (§2.1.3).
- "the number of trees cannot be seen as tuning parameter"; more trees are needed "for stable variable importance estimates" (§3.1).
- They recommend "the Brier score or the logarithmic loss" (§2.1.4).

**Bears on:** the forest grid and metric.

### Friedman (2001)
Greedy function approximation: a gradient boosting machine. Annals of Statistics 29(5): 1189–1232.

**Access:** full text of the 24 February 1999 preprint.

**Findings:**
- "Decreasing the value of ν increases the best value for M" (§5).
- Smaller ν gives "higher accuracy, with a diminishing return for ν < 0.125" (Table 1).
- M "should be made as large as is computationally convenient … The value of ν should then be adjusted so that LOF achieves its minimum close to the value chosen for M" (§5).
- The "misclassification error-rate … continues to decrease well after the logistic likelihood has reached its optimum" (§5).
- Trees with L = 2 had errors "23.2% larger" than the best, against 2–4% for L = 6, 11 or 21. "it is unlikely that large trees would ever be necessary" (§7, Fig. 6).

**Bears on:** the learning rate, early stopping and the leaf grid.

### Friedman (2002)
Stochastic gradient boosting. CSDA 38(4): 367–378.

**Access:** full text, partly garbled.

**Findings:**
- "the best value of the sampling fraction is approximately 40% … typical improvement of 11%" (n = 500, §3).
- At n = 5,000: "The optimal sampling fraction is closer to 60%."
- Randomization "is most effective for small samples, and with high capacity base learners."

**Bears on:** row subsampling.

### Ke et al. (2017)
LightGBM: A highly efficient gradient boosting decision tree. NeurIPS 30.

**Access:** full text.

**Findings:** the experiments use a "leaf-wise tree growth strategy" and run "until convergence by using early stopping" (§5.2). Its speed tricks (GOSS, EFB) matter only for very large data.

**Bears on:** num_leaves as the size control; early stopping.

### Chen and Guestrin (2016)
XGBoost: A scalable tree boosting system. KDD. arXiv 1603.02754.

**Access:** fetch tool.

**Findings:** "Shrinkage scales newly added weights by a factor η" (§2.3). Column subsampling "prevents over-fitting even more so than the traditional row sub-sampling."

**Bears on:** feature subsampling.

## Economics framing

### Mullainathan and Spiess (2017)
Machine Learning: An Applied Econometric Approach. Journal of Economic Perspectives 31(2): 87–106.

**Access:** full text (sendhil.org copy).

**Findings:**
- Hold-out R² (Table 1, p. 90): OLS 41.7%, tree 34.5%, lasso 43.3%, forest 45.5%, ensemble 45.9%. 150 covariates, 10,000 training and 41,808 hold-out houses.
- "a variable used in one partition may be unused in another. In fact, there are few stable patterns overall" (pp. 96–97).
- "Similar predictions can be produced using very different variables" (p. 97).
- With correlated variables, the choice "can effectively come down to the flip of a coin" (p. 98).

**Bears on:** the prediction framing, feature importance and baselines.

### Athey and Imbens (2019)
Machine Learning Methods That Economists Should Know About. Annual Review of Economics 11. arXiv 1903.10075.

**Access:** fetch tool.

**Findings:**
- "the variable selection that is implicit in these solutions is over-interpreted" (§3.1).
- Forests "require relatively little tuning and have great performance out-of-the-box" (§3.2).

**Bears on:** the prediction framing; forest tuning.

## Interpreting the result: how predictable is household take-up?

These papers bear on what our weak prediction result means: the best models are about 2.4% better than the base rate on the Brier score (see "Interpreting the results" in the methodology log). Unless noted, they were read in full by a reader who downloaded each PDF and searched the text. **Banerjee, Karlan and Zinman (2015)** was also read in full by me, page by page.

### Banerjee, Karlan and Zinman (2015)
Six Randomized Evaluations of Microcredit: Introduction and Further Steps. American Economic Journal: Applied Economics 7(1): 1–21. doi 10.1257/app.20140287. https://economics.mit.edu/sites/default/files/publications/Six%20Randomized%20Evaluations%20of%20Microcredit.pdf

**Access:** full text, published version (21 pages), read page by page.

**What it is.** It is the editors' introduction to a journal issue of six randomized trials of microcredit:
- Bosnia, Ethiopia, India (Hyderabad), Mexico, Mongolia and Morocco
- seven lenders, 2003–2012

The trials estimate the *effects* of access to microcredit. Predicting take-up comes up for two reasons:
1. It is evidence that non-experimental studies cannot control for who borrows.
2. It is a practical problem for the trials' statistical power.

**Findings:**
- **Why predicting take-up matters to them (p. 2).** In a non-experimental study, borrowers differ from non-borrowers. The question is "whether an econometrician can plausibly capture all the important factors." Their answer: "The modest R-squareds in the borrowing-likelihood models estimated in this volume suggest not. It is difficult to predict microcredit use even with a rich set of baseline characteristics of potential borrowers."
  - They give **no R² values** in this paper. The models are in the six papers' own tables.
- **Key takeaway 2 (p. 3):** "the difficulty of meeting the power challenge by predicting microcredit take-up (as noted above, this speaks to the likely importance of unobserved heterogeneity in borrowing and lending decisions, and hence to the value of large-sample randomization)."
- **Take-up is low (p. 10).** "these studies estimate take-up rates of study-specific loan products ranging from approximately 17 percent to 31 percent among their target populations." The exceptions are Bosnia (100%, marginal applicants) and Mongolia (50–57%, women who had signed up).
  - Table 2 (p. 7): take-up in treatment areas from the study lender was 18% (India, endline 1), 17% (Morocco) and 19% (Mexico). Our 17.5% sits in the same range.
- **Why low take-up is a problem for them (p. 9):** "The main downside of randomized program placement is typically a loss of statistical power, in large part because take-up rates are relatively low." The take-up gap between treatment and control areas is "as low as 9 percent." Three studies "compensated with a large sample size (Mexico) or methods for predicting take-up (India and Morocco)" (p. 10).
- **Morocco and India tried to predict take-up.**
  - Morocco's sampling frame was "(1) Households deemed likely borrowers, (2) random selection of households" (Table 1, p. 5).
  - On p. 14 and p. 19 they call "the progress in the India and Morocco studies in predicting take-up" "encouraging strides." That is a partial counterpoint: some prediction was possible, enough to improve the samples.
- **Selection on unobservables (p. 8).** Borrowers may differ in ways "that are difficult to measure, à la the longstanding concern with the confounding effects of 'spirit' and 'spunk'." Lenders also "select or ration from a pool of prospective borrowers" on factors "difficult for researchers to fully observe."

**The take-up models behind "modest R-squareds".** A second reader opened the six papers to find them. I checked three of the quotes against the downloaded text: Mexico p. 161, Morocco p. 126 and Ethiopia p. 69.
- **Every fit reported is in-sample.** No paper scores its take-up model on held-out households.
- **Mexico** (Angelucci, Karlan and Zinman, AEJ: Applied 7(1): 151–82, published version).
  - A regression of take-up on age, education, marital status, prior business and prior loan experience.
  - "we fail to predict loan take-up in our data (the adjusted R2 is only 4.1 percent in the entire endline). Therefore, we do not attempt to predict take-up in order to create a smaller sample frame with higher participation rates" (p. 161).
  - They had "purposefully surveyed a large number of households with the intent to use baseline data to predict who would borrow," but "our baseline data does not predict take-up well."
  - The NBER draft (w19827) gives 4.4%, and 2.3% in the subsample with a baseline.
- **Morocco** (Crépon, Devoto, Duflo and Parienté, AEJ: Applied 7(1): 123–50, published version and online appendix).
  - They built a score to find likely borrowers:
    - The first model is a logit on a 665-household pilot, with take-up 10.4% and 18 regressors such as self-employment activities, land, livestock, a prior formal loan and stated willingness to borrow. Pseudo R² 0.280 (Table A1).
    - Re-estimated on 2,246 endline households in treatment villages (take-up 15.8%, 22 variables plus village dummies): pseudo R² 0.148 (Online Appendix Table B8).
  - "the relatively small difference between the average household and one determined to be 'high probability' underscores how difficult it is to predict who will take up microcredit" (p. 126). Take-up was 17% in the high-score sample against 13% in the whole population.
  - The score did separate the tails. The effect on becoming a client was 0.364 in the top 30% of the score against 0.015 in the bottom 30% (Table 8, Panel C).
- **Ethiopia** (Tarozzi, Desai and Johnson, AEJ: Applied 7(1): 54–89, published version).
  - A weighted linear probability model with village fixed effects, on 3,528 households (Appendix Table B3).
  - The authors say "a number of variables are very strong predictors of borrowing from microcredit" (p. 69), but report no R². The predicted probabilities run from 0.034 to 0.808.
  - This partly contradicts the editors' summary.
- **India, Bosnia and Mongolia: no take-up model.**
  - India picked "likely borrowers" by a rule (residence of 3 or more years and a woman aged 18–55), not a model: "only a minority of 'likely borrowers' end up borrowing" (NBER draft, pp. 11–12).
  - Bosnia and Mongolia sampled people who had already applied or signed up.
- **What "in-sample" means here.** The model is fit on all households and its R² is computed on those same households. There is no training/test split and no cross-validation. The R² of a linear probability model is 1 − SSE/SST, which is the in-sample version of our "% better than the base rate on the Brier score." An in-sample R² can only rise as regressors are added, so it overstates how well the model would predict new households. Pseudo R² (McFadden) is the analogous in-sample measure on the log-likelihood (log loss) scale.
- **Comparison with ours.** Mexico's 4.1% is the closest analogue: an adjusted R² on a linear model, in-sample. Our 2.4% is out-of-sample on new villages, which is stricter. Morocco's pseudo R² of 0.15–0.28 is on the log-likelihood scale and in-sample, so it is not directly comparable. Our out-of-sample log-loss improvement over the base rate is about 2.9% (0.4508 against 0.4641).

**How it bears on our result:**
- **It supports it, for our outcome.** Across six countries, take-up of microcredit was hard to predict from rich baseline data. The authors read this as evidence that take-up depends on things a survey does not measure ("unobserved heterogeneity").
- **Where the setting differs:**
  - Their borrowing-likelihood models are fit and scored on the same households (in-sample; see above). Ours are scored on held-out villages, which is stricter. Even their optimistic in-sample fits were modest.
  - It qualifies it too: Ethiopia's authors call some predictors "very strong," and Morocco's score separated high and low takers well enough to target the sample.
  - Their regressors are baseline household characteristics. They have no network data.
  - Their outcome is borrowing from one lender in a trial; ours is BSS take-up.
  - Why they care: they want power for an impact study; we want to know which features predict.

### Salganik et al. (2020)
Measuring the predictability of life outcomes with a scientific mass collaboration. PNAS 117(15): 8398–8403. https://dcknox.github.io/files/FragileFamiliesTeam_MeasuringPredictabilityLifeOutcomes.pdf

**Access:** full text (PNAS version, author-hosted).

**Setting:** 160 teams predicted 6 outcomes for children in the US Fragile Families study, from thousands of variables, scored on held-out data.

**Findings:**
- "the best predictions were not very accurate and were only slightly better than those from a simple benchmark model" (abstract).
- The best had an "R2 Holdout of about 0.2 for material hardship and GPA and about 0.05 for the other four outcomes" (p. 3).
- The benchmark is a regression with "four predictor variables selected by a domain expert."
- The metric is 1 − MSE / "the mean squared error when predicting the mean of the training data" (Eq. 1). For their binary outcomes, this is exactly our "% better than the base rate" on the Brier score. Their roughly 0.05 compares with our roughly 0.024.
- "low predictive accuracy cannot easily be attributed to the limitations of any particular researcher or approach" (p. 5).

**Bears on:** the closest analogue; it reaches the same conclusion. **Differences:** US panel data, a long gap between predictors and outcome, no network data.

### Lundberg et al. (2024)
The origins of unpredictability in life outcome prediction tasks. PNAS 121(24): e2322973121.

**Access:** full text.

**Findings:**
- "unpredictability should be expected in many life outcome prediction tasks, even in the presence of complex algorithms and large datasets" (abstract).
- Error splits into learning error and irreducible error. Irreducible error "cannot be reduced by a new learning procedure; the only way it can be decreased is by changing the task" (p. 3).
- "With more cases, learning error would be smaller but irreducible error would be unchanged" (Sec. 6).

**Bears on:** a framework for the discussion. Four model families at the same ceiling points to irreducible error, not learning error.

### Banerjee, Chandrasekhar, Duflo and Jackson (2013), Science, on prediction levels
**Access:** full text of the article, the supplement and the NBER draft.

**Findings:**
- Every predictive claim is at the village level (n = 43). Table 3 regresses the "participation rate of nonleader households in a village" on leaders' centrality, with R² of 0.406–0.530.
- "we find no 'endorsement' effects."
- No household-level measure of predictive accuracy was found in any of the three documents.

**Bears on:** context, not contradiction. Their network result is about village aggregates, not which household adopts.

### Banerjee, Duflo, Glennerster and Kinnan, "The Miracle of Microfinance?"
NBER WP 18950 (2013); published in AEJ: Applied 7(1), 2015.

**Access:** full text of the working paper only.

**Finding:** "only 38% of households borrow from an MFI, and this is among households selected based on their relatively high propensity to take up microcredit" (Conclusion, p. 35). The paper cites BCDJ for low take-up in rural South India.

**Bears on:** context. Take-up is low even among households predicted to be likely borrowers.

### Hofman, Sharma and Watts (2017)
Prediction and explanation in social systems. Science 355: 486–488.

**Access:** full text.

**Findings ("Limits to prediction"):**
- Evaluation requires "the relevant baseline comparison… but also an understanding of the best possible performance."
- Imperfect prediction may arise because "the phenomenon itself is unpredictable."
- "where the theoretical limit is low… expectations for what can be explained should be reduced accordingly."

**Bears on:** leading with the improvement over the base rate.

### Martin, Hofman, Sharma, Anderson and Watts (2016)
Exploring limits to prediction in complex social systems. WWW. arXiv 1602.01013.

**Access:** full text.

**Findings:**
- The "best performing models can explain less than half of the variance" (abstract).
- "a single feature (past user success) performs almost as well on both datasets as all features combined" (p. 8).
- "adding more features… does not appreciably improve performance."

**Bears on:** the same pattern as ours, where a small feature set captures most of the gain. **Difference:** they predict the size of Twitter cascades, not who adopts.

### Aral, Muchnik and Sundararajan (2009)
Distinguishing influence-based contagion from homophily-driven diffusion in dynamic networks. PNAS 106(51): 21544–21549.

**Access:** full text.

**Finding:** previous methods "overestimate peer influence in product adoption decisions in this network by 300–700%," and "homophily explains >50% of the perceived behavioral contagion" (abstract; p. 21547).

**Bears on:** a mechanism for the weak network gain. Apparent network signal is often shared household traits, which our covariates already capture.

### Óskarsdóttir et al. (2019)
The value of big data for credit scoring: enhancing financial inclusion using mobile phone data and social network analytics. Applied Soft Computing 74: 26–39. arXiv 2002.09931.

**Access:** full-text preprint.

**Findings:**
- Call data "significantly increases their performance when measured in AUC" (abstract), "by 0.023 points in the best model" (p. 24).
- Table 4 (p. 18), random forest AUC:
  - sociodemographics: 0.8993
  - plus each person's own calling behavior: 0.9227
  - plus network-propagation features: 0.9224

**Bears on:** usually cited as "network data help," but the gain comes from individual behavior. Network-position features added nothing. **Difference:** a far more predictable outcome (credit default).

### Blumenstock, Cadamuro and On (2015)
Predicting poverty and wealth from mobile phone metadata. Science 350: 1073–1076.

**Access:** full text.

**Findings:**
- Individual wealth is predicted with a "cross-validated correlation coefficient r = 0.68" (p. 1073).
- District aggregates match survey data at r = 0.917 (p. 1076).
- Network-position features are "more useful in predicting poverty and wealth" (pp. 1075–76).

**Bears on:** a contrast. A slow-moving state (wealth) is predictable, and aggregates are easier to predict than individuals.

### Khan and Blumenstock (2016)
Predictors without Borders: Behavioral Modeling of Product Adoption in Three Developing Countries. KDD.

**Access:** full text.

**Findings:**
- Mobile-money adoption is predicted from call records with "classification accuracy between 71% and 78% in Ghana and Zambia, but only 58%-59% in Pakistan," on balanced samples (§5.2).
- On whether models transfer across countries: "our short answer to this question appears to be, 'No.'" (§5.3)

**Bears on:** mixed. Adoption is moderately predictable with massive behavioral data, and strongly depends on context. Accuracy on balanced samples is not comparable with our Brier score.

### Beaman, BenYishay, Magruder and Mobarak (seeding)
NBER WP 24912 (2018); published in AER 111(6), 2021.

**Access:** full text of the working paper.

**Finding:** "Compared to the benchmark rate of 3.8%, complex and simple villages both experience a 3.6 percentage point higher adoption rate" (§6.2).

**Bears on:** the opposite side, for seeding. This is a causal, village-level result about whom to inform, not about predicting individuals.

## Not read

- Malley et al. (2012), Probability machines, Methods Inf Med 51(1): blocked (403/500 errors and a captcha).
- Hand (2009) on AUC.
- Any SHAP paper.
- Zou and Hastie (2005) was not reopened; see `literature_notes.md`.
- Bakshy et al. (diffusion on Facebook), and the published (AER, AEJ) versions of Beaman et al. and Banerjee, Duflo, Glennerster and Kinnan.
