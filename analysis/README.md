# The analysis: predicting who takes up microfinance from village networks

This file explains the whole modelling stage for someone who has not seen the project: the question, the data the models use, how they were tested, how each model works (in detail for the **elastic net** and **boosting**), what came out, and how to present it. All numbers are from the run of 2026-12-07 (`results/village_r1_channels/`), which was independently re-checked. The decisions behind each choice, with literature, are in `../methodology_decision_log.md` (models) and `../data_treatment_decision_log.md` (data).

---

## 1. The one-paragraph version

In 43 villages in Karnataka, India, a microfinance lender (BSS) entered in 2007 and told a set of village "leaders" about its loans first. Before that, in 2006, researchers (Banerjee, Chandrasekhar, Duflo and Jackson, *Science* 2013) mapped who in each village is tied to whom on 12 kinds of relationships. **We ask whether a household's place in these networks predicts whether it takes up microfinance, in a village the model has never seen.** We compare six machine-learning models on 15 combinations of four feature blocks. **The answer:** household covariates (caste, housing, electricity) predict take-up a little better than guessing the average (about 2% lower Brier score). Who your contacts are (their wealth, caste) predicts almost as well on its own but overlaps with your own covariates. **Your own network position and your ties to leaders add nothing** once covariates are in. In this sample almost everyone is one step from a leader, so leader access cannot separate takers from non-takers. Networks seem to matter for how much a village adopts (BCDJ's finding), not for which households inside a village adopt.

---

## 2. Data the models use

**Outcome:** `MF` = 1 if the household ever took up BSS microfinance.

| Sample | Households | Take-up | Role |
|---|---|---|---|
| **Main:** surveyed non-leader households | 3,800 in 43 villages (34–143 per village) | 18.97% | All headline results |
| **Comparison:** all non-leader households | 8,441 | 17.5% | Robustness; includes households never surveyed, whose ties are under-measured |

- **Why surveyed only:** only 46% of households answered the network survey. The others appear only when someone else names them, so their ties are badly under-counted (mean degree 4.1 against 14.4).
- **Why non-leaders:** leaders were told directly by the bank, so their take-up is a different process.

The data decisions are in `../data_treatment_decision_log.md`, and the write-up notes are in `../notes for writeups/data_section_outline.md`.

**Features: four blocks, 235 features in all.**

| Block | What it is | Features | Examples |
|---|---|---|---|
| **C**, covariates | The household's own characteristics, plus caste and two survey flags | 32 | caste (general, OBC, SC, ST, minority), religion, rooms, beds, roof type, electricity, latrine, own/rent |
| **O**, own network position | 8 measures × 12 tie types | 96 | degree, 2-step reach, average neighbor degree, eigenvector centrality, k-core, harmonic closeness, betweenness, clustering |
| **L**, leader ties | 8 measures × 12 tie types | 96 | steps to the nearest leader as 4 categories (1, 2, 3+, no path); leaders within 1, 2 and 3 steps; share of neighbors who are leaders |
| **N**, neighborhood | Who your contacts are; a contact is anyone tied on any channel | 11 | contacts' mean rooms and beds, share with private electricity, share with the same caste, religion or roof |

- **The 12 tie types ("channels"):**
  - visit-go and visit-come
  - non-relatives socialized with
  - relatives
  - medical help
  - borrow money and lend money
  - kerosene/rice go and come
  - give advice
  - help with decisions
  - temple company
- **The combined "any tie" network is not used for O and L** (decision 2026-12-07). It repeats the channels, and in the main sample it barely varies: 86.5% of households are one step from a leader through some tie.

---

## 3. How the models were tested

**Question asked of every model:** given a household in a village the model has never seen, what is the probability it takes up?

**Nested cross-validation by village:**
- **Outer loop: scoring.**
  - The 43 villages are split into 5 folds of 8–9 villages, dealt so each fold has a similar spread of village take-up rates.
  - Each fold is held out once: the model is trained on the other 34–35 villages and predicts the held-out households.
  - Every household is therefore predicted exactly once, by a model that never saw its village.
- **Inner loop: tuning.**
  - Inside each outer training set, the training villages are split again into 5 inner folds.
  - Each candidate setting (penalty strength, tree size, and so on) is scored on the inner folds, and the best is chosen.
  - The held-out villages are never used for tuning, so the score is honest.
- **No leakage.** Every preprocessing step (standardizing features, dropping constant columns) is fit on training rows only.
- **Same folds everywhere.** The same outer folds are used for every model, feature set and sample, so all comparisons are on exactly the same households.

**Scores:**
- **Brier score (primary):** the mean of (actual − predicted probability)², where actual is 0 or 1. Lower is better. It rewards honest probabilities.
- **Log loss:** −mean[y·log p + (1−y)·log(1−p)]. Lower is better. It punishes confident mistakes more. All inner tuning uses log loss.
- **AUC:** the chance that a random taker gets a higher prediction than a random non-taker. 0.5 is random and 1 is perfect. It measures ranking only.
- **Why not accuracy:** at 19% take-up, predicting "nobody takes up" is already 81% accurate.

**Reference points:**
- **Base rate:** every held-out household is predicted at the training villages' take-up rate, about 0.19. Its Brier score is about 0.19 × 0.81 = **0.1538 (main)** and 0.1444 (comparison). A model has learned something only if it beats this.
- **Village-mean oracle (not a model):** every household is predicted at its own village's actual take-up rate.
  - **It "cheats":** no model could know a new village's rate.
  - **Its Brier score:** 0.1453 (main), 0.1380 (comparison).
  - **What it shows:** the gap between the base rate and the oracle is how much accuracy is available just from knowing which village a household is in. Our models are not allowed to use village identity.
- **% gain:** (base − model) / base.

**How big a difference matters:** reassigning villages to folds alone moved scores by about 0.001. Differences smaller than that are noise. We report fold-by-fold ranges and counts, not p-values, because cross-validation standard errors are known to be too small (Bengio and Grandvalet 2004).

**Feature sets and "permutations":**
- **The design:** every model is fit on all 15 non-empty combinations of the four blocks (C, O, L, N, C+O, …, C+O+L+N). That covers all 24 orders of adding the blocks one at a time.
- **Each order:** shows the Brier score after each step (figures in `report/02_permutations/orders_main/`).
- **Each block's share:** we average its added value over all 24 orders. This is its Shapley value, a standard fair split of credit when blocks overlap. The four shares add up to the full set's total gain.

---

## 4. The models at a glance

All models output a probability. The penalized logits are fit on standardized features (mean 0, SD 1, computed on training rows).

| Model | Idea | Tuned on inner folds |
|---|---|---|
| Lasso (CV) | Logit with an L1 penalty, which sets most coefficients to exactly 0 | penalty λ (30 values) |
| Lasso (1-SE) | Same, with the largest λ within one standard error of the best | λ |
| Relaxed lasso | Blend of the lasso and an unpenalized refit on the lasso's chosen features | λ and blend weight γ ∈ {0, 0.1, …, 1} |
| Plug-in lasso, and post-lasso | λ set by a formula, not by CV (the `hdm` rule); then refit unpenalized | none |
| **Elastic net** | Logit with a mix of L1 and L2 penalties | mix α and penalty λ |
| Random forest | Average of 500 deep trees on bootstrap samples | features per split (mtry), minimum leaf size |
| **Boosting** (LightGBM) | Many small trees added one at a time, each correcting the last | leaves per tree; number of trees by early stopping |

---

## 5. Elastic net in detail

### 5.1 What it is

The elastic net is a logistic regression with a penalty on the coefficients:

P(take-up | x) = 1 / (1 + exp(−(β₀ + x′β)))

The coefficients minimize

(1/n) Σᵢ logloss(yᵢ, pᵢ) + λ · [ α·Σⱼ|βⱼ| + (1−α)/2 · Σⱼ βⱼ² ]

- The first term is how badly the model fits the training households.
- **λ (lambda)** sets how strongly coefficients are pulled toward zero. A larger λ gives a simpler model, and at a large enough λ every coefficient is zero (the base rate).
- **α (alpha)** sets the mix of the two penalties:
  - **α = 1 is the lasso.** The L1 penalty Σ|β| sets many coefficients to exactly zero, which selects features. Among highly correlated features it tends to keep one and drop the rest, more or less arbitrarily.
  - **α = 0 is ridge.** The L2 penalty Σβ² shrinks all coefficients toward zero but keeps them all, and correlated features share the weight.
  - In between, it keeps groups of correlated features together while still dropping irrelevant ones (Zou and Hastie 2005). This is why it suits our data: e.g. visit-go and visit-come, or eight measures of one channel, are near-copies.
- The intercept β₀ is not penalized.
- Features are standardized first, so a coefficient means the change in log-odds per one standard deviation of the feature, and the penalty treats all features alike.

### 5.2 How it was fit and tuned (`models.py`, `model_elastic_net`, `fit_logit`)

1. **Standardize** the outer training rows and drop columns that are constant there. In the main sample these are `surveyed`, `hh_latrine_UNKNOWN` and `nbr_has_ties`.
2. **Grid of α:** {0.1, 0.5, 0.9, 0.95, 1}.
3. **For each α, a path of 30 λ values.** It starts at λ_max, the smallest λ at which all coefficients are zero, and falls geometrically to λ_max/1000.
4. **For each (α, λ),** fit on 4 inner folds and compute log loss on the fifth, rotating through all 5 inner folds.
5. **Pick the (α, λ) with the lowest mean inner log loss.** This is the minimum, not the 1-SE rule.
6. **Refit on the whole outer training set** at that (α, λ), and predict the held-out villages.
7. **Solver:** our own (scipy L-BFGS-B, with each coefficient split into positive and negative parts so exact zeros appear). It minimizes glmnet's objective and was checked against scikit-learn's solver (coefficient differences about 1e-4; optimality conditions met). We wrote it because scikit-learn's elastic-net logit was too slow for thousands of fits.

### 5.3 What it chose

- **α:** it overwhelmingly chose the most ridge-like value on the grid.
  - **Main sample:** α = 0.1 in 53 of 75 fits (15 sets × 5 folds); 0.5 in 10, 1 in 8, 0.9 in 4.
  - **Comparison sample:** α = 0.1 in 63 of 75.
  - **Full set:** α = 0.1 in every main fold.
  - **What this means:** with weak signal spread over many correlated features, the model does best by keeping many features with tiny coefficients rather than picking a few. Since 0.1 is the edge of the grid, smaller α or pure ridge might do slightly better (flagged in the methodology log).
- **λ and features kept:**
  - **Full set, main:** λ ≈ 0.09–0.12 (heavy shrinkage), keeping 40–63 of 235 features (about 51 per fold).
  - **Covariates only:** 6–20 of 32 kept.
- **How big the coefficients are:** small. The largest standardized coefficient is about 0.07 in log-odds per SD. Near 19% take-up that is about p(1−p)·β ≈ 0.154 × 0.07 ≈ 1 percentage point of predicted take-up per SD. The model's predictions therefore stay close to the average (90% of households get between 0.11 and 0.29).

### 5.4 What it found

**Scores (Brier; % gain over the base rate):**

| | C (covariates) | Full set (235) | Best set |
|---|---|---|---|
| Main (base 0.1538) | 0.1509 (1.9%) | 0.1510 (1.8%) | C |
| Comparison (base 0.1444) | 0.1413 (2.1%) | 0.1402 (2.9%) | C+L+N, 0.1399 |

- The elastic net beats the base rate in **all 5 folds**, on C and on the full set, in both samples.
- **AUC** is about 0.61 (main) and 0.63 (comparison, full set).
- **Calibration:** predictions are right on average by decile but span a narrow range.

**Each block's value, averaged over the 24 orders (main; drop in Brier × 1e-4):**
- covariates +16.4
- neighborhood +12.2
- own position −0.2
- leader ties −0.9

On the comparison sample: covariates +24.2, neighborhood +12.0, leader ties +2.7, own position +2.3.

**What the blocks show (main):**
- **Alone:** own position and leader ties do **not** beat the base rate (0.1541 and 0.1539). Neighborhood alone nearly matches covariates (0.1512 against 0.1509).
- **Combined:** adding anything to C changes the score by less than 0.0002, which is noise.

**Direction of the largest coefficients (main, full set, mean over folds):**
- **Lower predicted take-up:**
  - general caste (−0.069)
  - own private electricity (−0.058)
  - contacts with private electricity (−0.056)
  - visit-go average neighbor degree (−0.046)
  - same electricity as contacts (−0.041)
  - contacts' rooms (−0.038)
  - roof type 5 (−0.038)
  - more leaders within 3 steps among non-relatives (−0.034)
- **Higher predicted take-up:**
  - SC caste (+0.063)
  - eigenvector centrality in visit-come (+0.047), visit-go (+0.026) and relatives (+0.024)
  - government electricity (+0.031)
  - betweenness in the medical (+0.027) and non-relative (+0.022) channels
  - minority caste (+0.018)
- **The pattern:** poorer, lower-caste households, and households whose contacts are poorer, are predicted to take up more. That fits microcredit's target group. The network-position coefficients are small and their fold ranges often touch zero.

**What it leans on (permutation importance; shuffling a block on held-out villages, main):** covariates +0.0023, own position +0.0011, neighborhood +0.0010, leader ties +0.0002.

**Which channels it keeps** (`report/03_selection/selection_channel_measure_main.png`): eigenvector centrality in the visiting, relatives and advice channels; betweenness in the medical and non-relative channels; leaders within 3 steps in the non-relative and kerosene/rice channels. Selection of individual network features is unstable across folds, as expected with near-copies.

**Learning curve:** on main, the gain over the base rate rises up to about 2,300 training households and then levels off, with C and the full set equal. On the comparison sample the full set keeps gaining and ends above C (+0.0041 against +0.0030). With more households, the network features might pay off.

### 5.5 How to explain the elastic-net result in a presentation

The elastic net is the most stable model here: it beats the base rate in every fold, on every set containing C or N. It deals with the many near-copy network features by shrinking them all to nearly zero, choosing an almost-ridge mix. That it gains nothing from 203 network features beyond the 32 covariates is the cleanest evidence that, inside a village, network position does not add predictive information beyond what a household's own characteristics already carry.

---

## 6. Boosting (LightGBM) in detail

### 6.1 What it is

Gradient boosting builds the prediction as a sum of many small decision trees, added one at a time:

F_M(x) = F₀ + ν·f₁(x) + ν·f₂(x) + … + ν·f_M(x),  and  P(take-up | x) = 1 / (1 + exp(−F_M(x)))

- **F₀ is the starting point:** the log-odds of the training take-up rate (about log(0.19/0.81) ≈ −1.45). Before any tree, every household is predicted at the base rate.
- **Each new tree f_m fits what the current model gets wrong.** For log loss the "error" of household i is yᵢ − pᵢ (the negative gradient). The tree groups households into leaves by splitting on features, and each leaf gets a value that pushes those households' log-odds up or down. LightGBM sets leaf values with a second-order (Newton) step using the gradient and its curvature pᵢ(1−pᵢ).
- **The learning rate ν = 0.05 shrinks each tree's contribution,** so the model moves slowly and many small trees are needed. A smaller ν with more trees generally predicts better (Friedman 2001).
- **num_leaves** caps how many groups a tree can make. LightGBM grows trees leaf by leaf, always splitting the leaf that most reduces the loss, up to num_leaves. A tree with 4 leaves can capture simple interactions between two or three features.
- **Subsampling:** each tree sees a random 80% of the training households (subsample = 0.8) and a random 80% of the features (colsample_bytree = 0.8). This reduces overfitting.
- **Other settings are LightGBM defaults:** at least 20 households per leaf, features binned into up to 255 values, no depth limit beyond num_leaves.
- **Unlike the elastic net:** boosting does not need standardized features. It finds non-linear effects and interactions by itself (e.g. a channel mattering only for some castes). It has no coefficients, so we interpret it with SHAP (§6.4).

### 6.2 How it was tuned (`models.py`, `model_boosting`)

1. **For each num_leaves in {4, 8, 16, 32},** and each of the 5 inner folds, train up to 3,000 trees with **early stopping**. The inner validation villages' log loss is checked after every tree, and training stops once it hasn't improved for 100 trees. Record the best number of trees and its log loss.
2. **Pick the num_leaves with the lowest mean inner log loss.** The number of trees is the median of its 5 best iterations.
3. **Refit on the whole outer training set** with that num_leaves and number of trees (no early stopping now), then predict the held-out villages.

### 6.3 What it chose

**Tree size:** almost always the smallest trees on the grid.
- **Main sample:** 4 leaves in 39 of 75 fits (8 in 21, 16 in 7, 32 in 8).
- **Comparison sample:** 4 leaves in 57 of 75.
- **Covariates only (C):** 4 leaves in every fold, in both samples.

**Number of trees:** very few.
- **Main sample:** median 28 (range 5–117).
- **Comparison sample:** median 69 (range 17–212).
- **What this means:** with ν = 0.05, 28 trees move predictions only a little away from the base rate. Early stopping found that more trees start fitting noise almost immediately, which is the hallmark of a weak signal. In some main-sample folds with 16 or 32 leaves it stopped after 5–13 trees, close to predicting the base rate.
- **Edge of the grid:** 4 leaves is the smallest value tried, so 2-leaf trees (stumps) or stronger regularization might do slightly better (flagged).

### 6.4 What it found

**Scores:**

| | C (covariates) | Full set (235) |
|---|---|---|
| Main (base 0.1538) | **0.1507 (2.0%), the best score of any model on C** | 0.1526 (0.7%), clearly worse |
| Comparison (base 0.1444) | 0.1413 | **0.1397 (3.3%), the best score of any model on any set** |

- **Main sample:** boosting is the best model on covariates alone but gets worse as network features are added. The full set beats the base rate in only 3 of 5 folds, and AUC falls from 0.61 to 0.58. With 3,800 households and 235 features, many of them noisy and correlated, leaf-wise trees find splits on network features that fit the training villages but not new ones.
- **Comparison sample:** twice as many households, and the full set helps. Every block's share is positive: C +24.3, N +12.0, O +4.6, L +4.3 (×1e-4).
- **Block shares (main, ×1e-4):** covariates +11.3, neighborhood +1.8, own position +1.7, leader ties −4.4. Leader ties hurt boosting more than any other model.
- **Fold-by-fold:** see `report/by_model/boosting/orders_main/`. The right panel of each order figure shows whether the 5 folds agree at each step.

**SHAP: what moves each household's prediction** (`report/05_importance/shap_*`; `report/by_model/boosting/`):
- **What SHAP values are:** for each household, its log-odds prediction is split exactly into a contribution from each feature plus the starting value. The starting value averages −1.51 in log-odds, an 18% probability. The split is checked: contributions plus starting value equal the model's prediction.
- **Top features by average |SHAP| (main):**
  - share of contacts with the same electricity (0.069)
  - contacts' mean beds (0.052)
  - share of contacts with private electricity (0.047)
  - SC caste (0.039)
  - own private electricity (0.035)
  - general caste (0.033)
  - visit-go eigenvector centrality (0.032)
  - non-relative leaders within 3 steps (0.031)
- **Direction** (`shap_summary_top15_main.png`): high values of contacts' beds and private electricity push predictions down (better-off contacts mean lower take-up); SC caste pushes up; general caste pushes down.
- **Caution:** summed by block, SHAP ranks own position highest (0.158) ahead of neighborhood (0.152) and covariates (0.100). But the full-set boosting model predicts worse than boosting on C alone, so the large network contributions are partly the model fitting noise. SHAP describes what a model does, not whether that is right.

**Permutation importance (main):** neighborhood +0.0017, covariates +0.0011, own position +0.0010, leader ties +0.0008.
- **Which channels the model leans on:** visit-go, visit-come, give-advice and non-relative.
- **Channels where shuffling improves predictions:** kerosene/rice and help-decision. What the model learned from those does not carry over to new villages.

**Partial dependence:** predicted take-up falls by about 2–4 percentage points as contacts' electricity share or beds rise from low to high. SC caste raises it about 1.5 points; general caste lowers it about 1 point (forest) to 2 points (boosting).

### 6.5 How to explain the boosting result in a presentation

Boosting is the most flexible model and the clearest picture of the bias–variance trade-off. On covariates alone it is the best model, using tiny trees and few of them. Give it all 235 features with only 3,800 households and it overfits: it finds network patterns in the training villages that don't hold in new ones, and its score worsens. Double the households (the comparison sample) and the same model becomes the best overall, so the network features carry a small real signal that needs more data to extract. The tuning itself says the signal is weak: early stopping keeps only a few dozen trees of the smallest size.

---

## 7. The other models in brief

- **Lasso (CV):**
  - Main: C 0.1509; full set 0.1519, worse.
  - It keeps about 18 features on the full set; as near-copies are added it picks among them unstably.
- **Lasso (1-SE):** keeps no features in 63 of 75 main fits, so it equals the base rate. The 1-SE rule is too cautious for a signal this weak.
- **Relaxed lasso:** C 0.1516, full 0.1522. The blend weight varies by fold.
- **Plug-in post-lasso:**
  - C 0.1512; full set 0.1545, worse than the base rate.
  - The formula-based penalty keeps about 12 features on the full set, then refits them with no shrinkage. On noisy network features that refit overfits. Own position's share is −0.0020, the most negative of any model.
- **Random forest:**
  - Main: C 0.1509; full set 0.1507, the best full-set score on main, but within noise of C.
  - It is the only model where own position has a positive share (+5.9 ×1e-4).
  - Tuning chose the largest leaf size (20) in 98% of fits and small mtry, the forest's way of being simple (flagged).
- **Logit, nearly unpenalized, on C:** 0.1529. Better than the base rate but worse than every penalized model except Lasso (1-SE): even 32 covariates are enough for overfitting to cost.

---

## 8. Main results, in order of importance

1. **Covariates beat the base rate by about 2%,** in every fold, for every reasonable model (Brier 0.1507–0.1516 against 0.1538). The predictive information is real but small, consistent with the microcredit literature: "It is difficult to predict microcredit use even with a rich set of baseline characteristics" (Banerjee, Karlan and Zinman 2015, p. 2).
2. **Network position and leader ties add nothing on the main sample.** Averaged over all orders, own position and leader ties have zero or negative value for the penalized models, and leader ties for every model. Alone they do not beat the base rate (except own position in the two tree models, slightly).
3. **Who your contacts are (neighborhood) predicts almost as well as your own covariates,** but the two overlap: whichever enters first takes the credit (`value_by_position`). This fits homophily: people are tied to people like them, so a household's contacts reveal its own type (Shalizi and Thomas 2011).
4. **Access to leaders is near-universal:** 86.5% of households are one step from a leader through some tie and none is cut off (`report/10_sample/leader_steps_by_channel_main.png`). A feature that hardly varies cannot predict.
5. **The predictable variation is mostly between villages.**
   - Knowing each village's take-up rate (the oracle) would cut the Brier score to 0.1453. The best model reaches 0.1507, about a third of that gap.
   - The models barely see village-level differences: village predictions are compressed toward the mean (`report/08_where_and_whom/by_village_main.png`).
   - They rank households inside a village about as well as across villages (within-village AUC about 0.6).
   - BCDJ's network findings are about village take-up. Ours suggest networks shape how much a village adopts, not which households within it.
6. **With more households (comparison sample), the network blocks add a little** (best full set 3.3% against 2.1% for C), and the learning curve is still rising. This may partly reflect the measurement artifact in unsurveyed households, so it is read cautiously.
7. **Targeting:** take-up among the top 20% of predictions is 24–28%, against 19% overall (lift about 1.3–1.5).

**Caveats:**
- All of this is prediction, not cause and effect.
- There was one assignment of villages to folds, and differences under about 0.001 are noise.
- Several tuning grids sat at their edge (§5.3, §6.3).
- Network features come from a 46% sample of households.

---

## 9. How to present it: a suggested slide outline

Figures are in `results/village_r1_channels/report/`. Each folder has a `HOW_TO_READ.md` explaining every figure type.

1. **Question and setting.** BCDJ villages, leaders as entry points, 12 tie types. Figure: `10_sample/leader_steps_by_channel_main.png`.
2. **Data and sample.** 3,800 surveyed non-leaders, 19% take-up, why surveyed only. Figure: `10_sample/takeup_by_village_main.png` (villages differ a lot).
3. **Design.** Village-held-out nested CV; base rate and oracle; Brier score. Use §3 of this file; a diagram of folds helps.
4. **The four blocks and 24 orders.** Show one order figure: `02_permutations/orders_main/order_01_C-O-L-N.png`, then one starting with network blocks, `order_19_O-L-N-C.png`.
5. **The headline result.** `00_headline/summary_main.md` (table) and `01_scores/brier_by_set_main.png`.
6. **Credit to each block.** `02_permutations/block_shares_main.png`, and `value_by_position_main.png` for the C/N overlap.
7. **Elastic net deep dive.**
   - `by_model/elastic_net/orders_main/` (pick 2 orders)
   - `by_model/elastic_net/coefficients_top30_main.png`
   - `by_model/elastic_net/selection_channel_measure_main.png`
   - the α = 0.1 story (§5.3)
8. **Boosting deep dive.**
   - `by_model/boosting/brier_by_set_main.png` (good on C, worse on the full set)
   - `05_importance/shap_summary_top15_main.png`
   - the tiny-trees, few-trees story (§6.3)
   - the comparison sample, where it wins
9. **What the models lean on, and why that differs from what adds value.** `05_importance/permutation_channel_main.png` beside `block_shares_main.png`.
10. **Where and for whom.** `08_where_and_whom/by_village_main.png`, `lift_main.png`.
11. **Interpretation.** Networks predict village-level adoption, not household choice; access is saturated; homophily. Literature in `../notes for writeups/analysis_section_outline.md` §7.
12. **Limitations and next steps.**
    - widen the tuning grids
    - repeat the fold assignment
    - leaders' diffusion centrality as a village-level feature
    - inference designs, which would need exogenous variation

---

## 10. Glossary

- **Base rate:** predicting everyone at the average take-up rate; the score to beat.
- **Brier score:** mean squared error of probabilities; lower is better.
- **Channel / tie type:** one of the 12 relationship questions (e.g. "who do you borrow money from").
- **Cross-validation (CV), nested:** an outer loop scores, an inner loop tunes; villages are held out whole.
- **Early stopping:** stop adding boosting trees once held-out loss stops improving.
- **Eigenvector centrality:** how connected your contacts are, recursively; high = tied to well-connected people.
- **Elastic net, α, λ:** penalized logit; α mixes lasso (1) and ridge (0); λ is the penalty strength.
- **Fold:** a group of 8–9 villages held out together.
- **Learning rate (ν):** how much each boosting tree counts.
- **Oracle (village-mean):** predicts each household at its own village's actual take-up; a reference, not a model.
- **Permutation importance:** how much the score worsens when a group of features is shuffled; what a fitted model leans on.
- **SHAP value:** a household's prediction split into per-feature contributions (boosting).
- **Shapley value of a block:** its added value averaged over all orders of adding blocks.

---

## 11. Files and how to rerun

| Notebook | What it does | Time |
|---|---|---|
| `01_setup_folds_baselines` | samples, blocks, folds, base rate, logit, oracle | seconds |
| `02_lasso_variants` | lasso (CV, 1-SE), relaxed lasso, plug-in lasso and post-lasso; solver check | ~9 min |
| `03_elastic_net` | elastic net | ~17 min |
| `04_random_forest` | random forest | ~87 min |
| `05_boosting` | boosting | ~16 min |
| `06_compare_results` | pooled and fold scores, block shares, the 24 orders | seconds |
| `07_interpretation` | refits for coefficients, permutation importance, SHAP, partial dependence, learning curve | ~12 min |
| `08_report` | the figure and table pack, `report/` | ~1 min |

- **Code files:**
  - `models.py`: data loading, folds, models, scoring
  - `interpret.py`: interpretation refits
  - `report.py`: figures and tables
  - `report_guides.py`: the HOW_TO_READ text
- **Run the notebooks** in order with `jupyter nbconvert --to notebook --execute --inplace <name>.ipynb`, using the project's `.venv`.
- **Switches:**
  - `MF_LAYERS=all`: puts the combined layer back
  - `MF_SPLIT=household`: random household folds instead of village folds
  - `MF_REPEATS=5`: repeated fold assignments
- **Where results go:** `results/<split>_r<repeats>[_channels]/`. The previous run (with the combined layer, nested blocks B1–B4) is kept in `results/village_r1/` for comparison (`report/11_old_vs_new/`).
- **Checks the notebooks assert:**
  - every household is held out exactly once
  - no village is in both training and test rows
  - the base rate is about 0.154
  - the solver matches scikit-learn
  - block shares add up to the full set's value
  - refits reproduce the saved predictions
  - every figure has a guide

**Open decisions (yours):**
- whether to widen the tuning grids and rerun (about 2 hours)
- village vs household folds, and the number of repeats
- whether to add village-level leader centrality as a feature
