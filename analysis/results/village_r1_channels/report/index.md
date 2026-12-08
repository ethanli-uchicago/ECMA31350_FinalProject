# Figure and table pack: index

Run: `village_r1_channels` (village folds, 1 repeat, own-position and leader features on the 12 channels only). Feature sets: C = covariates + caste + survey flags, O = own network position, L = leader ties, N = neighborhood; C+O+L+N is the full set (235 features). Every score is on households in villages the model never saw. Everything is descriptive prediction; no coefficient or importance is a causal effect, and with correlated features the weight is split across near-copies (Zou and Hastie 2005; Strobl et al. 2008).

Tables come as .csv (for Sheets) and .md (for pasting); figures as .png. Sign convention: every gain is base (or smaller set) minus model Brier, so positive = better; the one exception is `11_old_vs_new` (new minus old, negative = the new run is better). Colors: in figures by model, each model keeps one color throughout; in figures by block, color = block (covariates blue, own position orange, leader ties aqua, neighborhood yellow).

Every folder has a `HOW_TO_READ.md` with an interpretation guide for each type of figure in it.

**Two ways to browse.** The numbered folders compare all models in each figure. `by_model/<model>/` has the same kinds of figures for one model only (lasso_cv_min, relaxed_lasso, plugin_post, elastic_net, random_forest, boosting), including one figure per order of adding blocks with each fold shown. For the Brier score as blocks are added in each of the 24 orders, see `02_permutations/orders_main/` (all models per figure) or `by_model/<model>/orders_main/` (and the `orders_all_nonleaders/` folders for the comparison sample).

## 00_headline

Start here: a one-table summary per sample (Brier, % gain, AUC, folds beating the base rate, for C and the full set) and copies of the figures most likely to go in the write-up. Guide: `HOW_TO_READ.md`.

**Figures**
- `brier_heatmap_main.png`: (copy of 01_scores/brier_heatmap_main.png) Every model × feature set: drop in Brier from the base rate (positive = better), main sample (3,800 surveyed non-leaders).
- `gain_vs_base_by_fold.png`: (copy of 01_scores/gain_vs_base_by_fold.png) Fold-by-fold gain over the base rate for C and the full set; one dot per fold. Shows how noisy the scores are.
- `brier_by_set_main.png`: (copy of 01_scores/brier_by_set_main.png) Every feature set, all six main models, with base-rate and village-oracle lines, main sample (3,800 surveyed non-leaders).
- `block_shares_main.png`: (copy of 02_permutations/block_shares_main.png) Order-averaged (Shapley) value of each block per model, main sample (3,800 surveyed non-leaders).
- `block_shares_all_nonleaders.png`: (copy of 02_permutations/block_shares_all_nonleaders.png) Order-averaged (Shapley) value of each block per model, comparison sample (8,441 non-leaders).
- `order_01_C-O-L-N.png`: (copy of 02_permutations/orders_main/order_01_C-O-L-N.png) Brier after each step of adding blocks in the order covariates → own position → leader ties → neighborhood, every model, main sample (3,800 surveyed non-leaders).
- `selection_top30_main.png`: (copy of 03_selection/selection_top30_main.png) Most frequently selected features (penalized models), full set, main sample (3,800 surveyed non-leaders).
- `selection_channel_measure_main.png`: (copy of 03_selection/selection_channel_measure_main.png) Which channel and which network measure the elastic net keeps, main sample (3,800 surveyed non-leaders).
- `coefficients_top30_elastic_net_main.png`: (copy of 04_coefficients/coefficients_top30_elastic_net_main.png) Direction and size of the elastic net's largest coefficients, with fold-to-fold range, main sample (3,800 surveyed non-leaders).
- `permutation_channel_main.png`: (copy of 05_importance/permutation_channel_main.png) Which channels the fitted models rely on (shuffle test on held-out villages), main sample (3,800 surveyed non-leaders).
- `shap_summary_top15_main.png`: (copy of 05_importance/shap_summary_top15_main.png) Each dot is a held-out household: how each top feature moves its predicted take-up, main sample (3,800 surveyed non-leaders).
- `lift_main.png`: (copy of 07_predictions/lift_main.png) How much higher take-up is among the top-predicted households, main sample (3,800 surveyed non-leaders).
- `by_village_main.png`: (copy of 08_where_and_whom/by_village_main.png) Village-level calibration and village-by-village gain over the base rate, main sample (3,800 surveyed non-leaders).
- `learning_curve.png`: (copy of 09_learning_curve/learning_curve.png) Would more villages help? Gain over the base rate as the training set grows.
- `leader_steps_by_channel_main.png`: (copy of 10_sample/leader_steps_by_channel_main.png) How close households are to a leader through each type of tie (the combined row shows the near-universal access), main sample (3,800 surveyed non-leaders).

**Tables**
- `summary_main.csv / .md`: Headline table, main sample (3,800 surveyed non-leaders): pooled Brier, % gain over the base rate (0.1538), AUC and folds beating the base rate, for covariates only (C) and the full set (C+O+L+N, 235 features). Village-mean oracle (not a model): 0.1453.
- `summary_all_nonleaders.csv / .md`: Headline table, comparison sample (8,441 non-leaders): pooled Brier, % gain over the base rate (0.1444), AUC and folds beating the base rate, for covariates only (C) and the full set (C+O+L+N, 235 features). Village-mean oracle (not a model): 0.1380.

## 01_scores

How well every model and feature set predicts: Brier, log loss, AUC, improvement over the base rate, fold by fold. Guide: `HOW_TO_READ.md`.

**Figures**
- `brier_heatmap_main.png`: Every model × feature set: drop in Brier from the base rate (positive = better), main sample (3,800 surveyed non-leaders).
- `auc_heatmap_main.png`: Every model × feature set, held-out AUC, main sample (3,800 surveyed non-leaders).
- `logloss_heatmap_main.png`: Every model × feature set: drop in log loss from the base rate, main sample (3,800 surveyed non-leaders).
- `brier_heatmap_all_nonleaders.png`: Every model × feature set: drop in Brier from the base rate (positive = better), comparison sample (8,441 non-leaders).
- `auc_heatmap_all_nonleaders.png`: Every model × feature set, held-out AUC, comparison sample (8,441 non-leaders).
- `logloss_heatmap_all_nonleaders.png`: Every model × feature set: drop in log loss from the base rate, comparison sample (8,441 non-leaders).
- `gain_vs_base_by_fold.png`: Fold-by-fold gain over the base rate for C and the full set; one dot per fold. Shows how noisy the scores are.
- `brier_by_set_main.png`: Every feature set, all six main models, with base-rate and village-oracle lines, main sample (3,800 surveyed non-leaders).
- `brier_by_set_all_nonleaders.png`: Every feature set, all six main models, with base-rate and village-oracle lines, comparison sample (8,441 non-leaders).

**Tables**
- `brier_pooled_main.csv / .md`: Pooled held-out brier for every model (rows) and feature set (columns), main sample (3,800 surveyed non-leaders). Lower is better.
- `logloss_pooled_main.csv / .md`: Pooled held-out logloss for every model (rows) and feature set (columns), main sample (3,800 surveyed non-leaders). Lower is better.
- `auc_pooled_main.csv / .md`: Pooled held-out auc for every model (rows) and feature set (columns), main sample (3,800 surveyed non-leaders). Higher is better; 0.5 is no ranking.
- `improvement_pct_main.csv / .md`: % improvement in Brier over the base rate (0.1538), main sample (3,800 surveyed non-leaders). Positive = better than the base rate.
- `baselines_main.csv / .md`: Baselines and the village-mean oracle, main sample (3,800 surveyed non-leaders).
- `brier_pooled_all_nonleaders.csv / .md`: Pooled held-out brier for every model (rows) and feature set (columns), comparison sample (8,441 non-leaders). Lower is better.
- `logloss_pooled_all_nonleaders.csv / .md`: Pooled held-out logloss for every model (rows) and feature set (columns), comparison sample (8,441 non-leaders). Lower is better.
- `auc_pooled_all_nonleaders.csv / .md`: Pooled held-out auc for every model (rows) and feature set (columns), comparison sample (8,441 non-leaders). Higher is better; 0.5 is no ranking.
- `improvement_pct_all_nonleaders.csv / .md`: % improvement in Brier over the base rate (0.1444), comparison sample (8,441 non-leaders). Positive = better than the base rate.
- `baselines_all_nonleaders.csv / .md`: Baselines and the village-mean oracle, comparison sample (8,441 non-leaders).
- `brier_by_fold_main.csv / .md`: Brier per outer fold (8-9 held-out villages each) for the covariates-only set C and the full set, main sample (3,800 surveyed non-leaders).
- `brier_by_fold_all_nonleaders.csv / .md`: Brier per outer fold (8-9 held-out villages each) for the covariates-only set C and the full set, comparison sample (8,441 non-leaders).
- `folds_beating_base_main.csv / .md`: Number of the 5 held-out folds in which each model beats the base rate by more than 1e-09 (smaller gains are floating-point noise, e.g. Lasso 1-SE keeping nothing), main sample (3,800 surveyed non-leaders).
- `folds_beating_base_all_nonleaders.csv / .md`: Number of the 5 held-out folds in which each model beats the base rate by more than 1e-09 (smaller gains are floating-point noise, e.g. Lasso 1-SE keeping nothing), comparison sample (8,441 non-leaders).

## 02_permutations

How the score changes as blocks are added in every order: order-averaged (Shapley) values, value by position, all 24 paths, the gain from adding each block to each set, direct comparisons. Guide: `HOW_TO_READ.md`.

**Figures**
- `block_shares_main.png`: Order-averaged (Shapley) value of each block per model, main sample (3,800 surveyed non-leaders).
- `value_by_position_main.png`: Does a block help only when added first? Added value by position, per model, main sample (3,800 surveyed non-leaders).
- `all_orders_overview_main.png`: Overview: all 24 orders overlaid, one panel per model (02_permutations/orders_main/ has one figure per order), main sample (3,800 surveyed non-leaders).
- `lattice_elastic_net_main.png`: Elastic net: the gain from adding each block to every set that lacks it, main sample (3,800 surveyed non-leaders).
- `lattice_random_forest_main.png`: Random forest: the gain from adding each block to every set that lacks it, main sample (3,800 surveyed non-leaders).
- `block_shares_all_nonleaders.png`: Order-averaged (Shapley) value of each block per model, comparison sample (8,441 non-leaders).
- `value_by_position_all_nonleaders.png`: Does a block help only when added first? Added value by position, per model, comparison sample (8,441 non-leaders).
- `all_orders_overview_all_nonleaders.png`: Overview: all 24 orders overlaid, one panel per model (02_permutations/orders_all_nonleaders/ has one figure per order), comparison sample (8,441 non-leaders).
- `lattice_elastic_net_all_nonleaders.png`: Elastic net: the gain from adding each block to every set that lacks it, comparison sample (8,441 non-leaders).
- `lattice_random_forest_all_nonleaders.png`: Random forest: the gain from adding each block to every set that lacks it, comparison sample (8,441 non-leaders).

**Tables**
- `block_shares_main.csv / .md`: Each block's added value averaged over all 24 orders (Shapley value; drop in Brier, higher is better), mean over the 5 folds, main sample (3,800 surveyed non-leaders).
- `block_shares_folds_positive_main.csv / .md`: In how many of the 5 folds each block's order-averaged value is above 1e-09 (i.e. really positive), main sample (3,800 surveyed non-leaders).
- `value_by_position_main.csv / .md`: Mean added value of each block when added 1st, 2nd, 3rd or 4th (over orders and folds), main sample (3,800 surveyed non-leaders).
- `order_paths_main.csv / .md`: Pooled Brier after each step of each of the 24 orders, per model, main sample (3,800 surveyed non-leaders).
- `lattice_elastic_net_main.csv / .md`: Elastic net: drop in pooled Brier from adding each block (columns) to each feature set (rows); blank = block already in the set; higher is better, main sample (3,800 surveyed non-leaders).
- `lattice_random_forest_main.csv / .md`: Random forest: drop in pooled Brier from adding each block (columns) to each feature set (rows); blank = block already in the set; higher is better, main sample (3,800 surveyed non-leaders).
- `lattice_boosting_main.csv / .md`: Boosting: drop in pooled Brier from adding each block (columns) to each feature set (rows); blank = block already in the set; higher is better, main sample (3,800 surveyed non-leaders).
- `lattice_lasso_cv_min_main.csv / .md`: Lasso (CV): drop in pooled Brier from adding each block (columns) to each feature set (rows); blank = block already in the set; higher is better, main sample (3,800 surveyed non-leaders).
- `block_shares_all_nonleaders.csv / .md`: Each block's added value averaged over all 24 orders (Shapley value; drop in Brier, higher is better), mean over the 5 folds, comparison sample (8,441 non-leaders).
- `block_shares_folds_positive_all_nonleaders.csv / .md`: In how many of the 5 folds each block's order-averaged value is above 1e-09 (i.e. really positive), comparison sample (8,441 non-leaders).
- `value_by_position_all_nonleaders.csv / .md`: Mean added value of each block when added 1st, 2nd, 3rd or 4th (over orders and folds), comparison sample (8,441 non-leaders).
- `order_paths_all_nonleaders.csv / .md`: Pooled Brier after each step of each of the 24 orders, per model, comparison sample (8,441 non-leaders).
- `lattice_elastic_net_all_nonleaders.csv / .md`: Elastic net: drop in pooled Brier from adding each block (columns) to each feature set (rows); blank = block already in the set; higher is better, comparison sample (8,441 non-leaders).
- `lattice_random_forest_all_nonleaders.csv / .md`: Random forest: drop in pooled Brier from adding each block (columns) to each feature set (rows); blank = block already in the set; higher is better, comparison sample (8,441 non-leaders).
- `lattice_boosting_all_nonleaders.csv / .md`: Boosting: drop in pooled Brier from adding each block (columns) to each feature set (rows); blank = block already in the set; higher is better, comparison sample (8,441 non-leaders).
- `lattice_lasso_cv_min_all_nonleaders.csv / .md`: Lasso (CV): drop in pooled Brier from adding each block (columns) to each feature set (rows); blank = block already in the set; higher is better, comparison sample (8,441 non-leaders).
- `direct_questions_main.csv / .md`: Direct comparisons, fold by fold (gain = drop in Brier; positive = the first set is better; a fold counts as improved only if the gain exceeds 1e-09), main sample (3,800 surveyed non-leaders).
- `direct_questions_all_nonleaders.csv / .md`: Direct comparisons, fold by fold (gain = drop in Brier; positive = the first set is better; a fold counts as improved only if the gain exceeds 1e-09), comparison sample (8,441 non-leaders).

## 02_permutations/orders_all_nonleaders

How the score changes as blocks are added in every order: order-averaged (Shapley) values, value by position, all 24 paths, the gain from adding each block to each set, direct comparisons. Guide: `HOW_TO_READ.md`.

**Figures**
- `order_01_C-O-L-N.png`: Brier after each step of adding blocks in the order covariates → own position → leader ties → neighborhood, every model, comparison sample (8,441 non-leaders).
- `order_02_C-O-N-L.png`: Brier after each step of adding blocks in the order covariates → own position → neighborhood → leader ties, every model, comparison sample (8,441 non-leaders).
- `order_03_C-L-O-N.png`: Brier after each step of adding blocks in the order covariates → leader ties → own position → neighborhood, every model, comparison sample (8,441 non-leaders).
- `order_04_C-L-N-O.png`: Brier after each step of adding blocks in the order covariates → leader ties → neighborhood → own position, every model, comparison sample (8,441 non-leaders).
- `order_05_C-N-O-L.png`: Brier after each step of adding blocks in the order covariates → neighborhood → own position → leader ties, every model, comparison sample (8,441 non-leaders).
- `order_06_C-N-L-O.png`: Brier after each step of adding blocks in the order covariates → neighborhood → leader ties → own position, every model, comparison sample (8,441 non-leaders).
- `order_07_O-C-L-N.png`: Brier after each step of adding blocks in the order own position → covariates → leader ties → neighborhood, every model, comparison sample (8,441 non-leaders).
- `order_08_O-C-N-L.png`: Brier after each step of adding blocks in the order own position → covariates → neighborhood → leader ties, every model, comparison sample (8,441 non-leaders).
- `order_09_O-L-C-N.png`: Brier after each step of adding blocks in the order own position → leader ties → covariates → neighborhood, every model, comparison sample (8,441 non-leaders).
- `order_10_O-L-N-C.png`: Brier after each step of adding blocks in the order own position → leader ties → neighborhood → covariates, every model, comparison sample (8,441 non-leaders).
- `order_11_O-N-C-L.png`: Brier after each step of adding blocks in the order own position → neighborhood → covariates → leader ties, every model, comparison sample (8,441 non-leaders).
- `order_12_O-N-L-C.png`: Brier after each step of adding blocks in the order own position → neighborhood → leader ties → covariates, every model, comparison sample (8,441 non-leaders).
- `order_13_L-C-O-N.png`: Brier after each step of adding blocks in the order leader ties → covariates → own position → neighborhood, every model, comparison sample (8,441 non-leaders).
- `order_14_L-C-N-O.png`: Brier after each step of adding blocks in the order leader ties → covariates → neighborhood → own position, every model, comparison sample (8,441 non-leaders).
- `order_15_L-O-C-N.png`: Brier after each step of adding blocks in the order leader ties → own position → covariates → neighborhood, every model, comparison sample (8,441 non-leaders).
- `order_16_L-O-N-C.png`: Brier after each step of adding blocks in the order leader ties → own position → neighborhood → covariates, every model, comparison sample (8,441 non-leaders).
- `order_17_L-N-C-O.png`: Brier after each step of adding blocks in the order leader ties → neighborhood → covariates → own position, every model, comparison sample (8,441 non-leaders).
- `order_18_L-N-O-C.png`: Brier after each step of adding blocks in the order leader ties → neighborhood → own position → covariates, every model, comparison sample (8,441 non-leaders).
- `order_19_N-C-O-L.png`: Brier after each step of adding blocks in the order neighborhood → covariates → own position → leader ties, every model, comparison sample (8,441 non-leaders).
- `order_20_N-C-L-O.png`: Brier after each step of adding blocks in the order neighborhood → covariates → leader ties → own position, every model, comparison sample (8,441 non-leaders).
- `order_21_N-O-C-L.png`: Brier after each step of adding blocks in the order neighborhood → own position → covariates → leader ties, every model, comparison sample (8,441 non-leaders).
- `order_22_N-O-L-C.png`: Brier after each step of adding blocks in the order neighborhood → own position → leader ties → covariates, every model, comparison sample (8,441 non-leaders).
- `order_23_N-L-C-O.png`: Brier after each step of adding blocks in the order neighborhood → leader ties → covariates → own position, every model, comparison sample (8,441 non-leaders).
- `order_24_N-L-O-C.png`: Brier after each step of adding blocks in the order neighborhood → leader ties → own position → covariates, every model, comparison sample (8,441 non-leaders).

**Tables**
- `orders_table_all_nonleaders.csv / .md`: Pooled Brier after each step, for every order and model, comparison sample (8,441 non-leaders). Each step cell gives the feature set reached at that step and its Brier score.

## 02_permutations/orders_main

How the score changes as blocks are added in every order: order-averaged (Shapley) values, value by position, all 24 paths, the gain from adding each block to each set, direct comparisons. Guide: `HOW_TO_READ.md`.

**Figures**
- `order_01_C-O-L-N.png`: Brier after each step of adding blocks in the order covariates → own position → leader ties → neighborhood, every model, main sample (3,800 surveyed non-leaders).
- `order_02_C-O-N-L.png`: Brier after each step of adding blocks in the order covariates → own position → neighborhood → leader ties, every model, main sample (3,800 surveyed non-leaders).
- `order_03_C-L-O-N.png`: Brier after each step of adding blocks in the order covariates → leader ties → own position → neighborhood, every model, main sample (3,800 surveyed non-leaders).
- `order_04_C-L-N-O.png`: Brier after each step of adding blocks in the order covariates → leader ties → neighborhood → own position, every model, main sample (3,800 surveyed non-leaders).
- `order_05_C-N-O-L.png`: Brier after each step of adding blocks in the order covariates → neighborhood → own position → leader ties, every model, main sample (3,800 surveyed non-leaders).
- `order_06_C-N-L-O.png`: Brier after each step of adding blocks in the order covariates → neighborhood → leader ties → own position, every model, main sample (3,800 surveyed non-leaders).
- `order_07_O-C-L-N.png`: Brier after each step of adding blocks in the order own position → covariates → leader ties → neighborhood, every model, main sample (3,800 surveyed non-leaders).
- `order_08_O-C-N-L.png`: Brier after each step of adding blocks in the order own position → covariates → neighborhood → leader ties, every model, main sample (3,800 surveyed non-leaders).
- `order_09_O-L-C-N.png`: Brier after each step of adding blocks in the order own position → leader ties → covariates → neighborhood, every model, main sample (3,800 surveyed non-leaders).
- `order_10_O-L-N-C.png`: Brier after each step of adding blocks in the order own position → leader ties → neighborhood → covariates, every model, main sample (3,800 surveyed non-leaders).
- `order_11_O-N-C-L.png`: Brier after each step of adding blocks in the order own position → neighborhood → covariates → leader ties, every model, main sample (3,800 surveyed non-leaders).
- `order_12_O-N-L-C.png`: Brier after each step of adding blocks in the order own position → neighborhood → leader ties → covariates, every model, main sample (3,800 surveyed non-leaders).
- `order_13_L-C-O-N.png`: Brier after each step of adding blocks in the order leader ties → covariates → own position → neighborhood, every model, main sample (3,800 surveyed non-leaders).
- `order_14_L-C-N-O.png`: Brier after each step of adding blocks in the order leader ties → covariates → neighborhood → own position, every model, main sample (3,800 surveyed non-leaders).
- `order_15_L-O-C-N.png`: Brier after each step of adding blocks in the order leader ties → own position → covariates → neighborhood, every model, main sample (3,800 surveyed non-leaders).
- `order_16_L-O-N-C.png`: Brier after each step of adding blocks in the order leader ties → own position → neighborhood → covariates, every model, main sample (3,800 surveyed non-leaders).
- `order_17_L-N-C-O.png`: Brier after each step of adding blocks in the order leader ties → neighborhood → covariates → own position, every model, main sample (3,800 surveyed non-leaders).
- `order_18_L-N-O-C.png`: Brier after each step of adding blocks in the order leader ties → neighborhood → own position → covariates, every model, main sample (3,800 surveyed non-leaders).
- `order_19_N-C-O-L.png`: Brier after each step of adding blocks in the order neighborhood → covariates → own position → leader ties, every model, main sample (3,800 surveyed non-leaders).
- `order_20_N-C-L-O.png`: Brier after each step of adding blocks in the order neighborhood → covariates → leader ties → own position, every model, main sample (3,800 surveyed non-leaders).
- `order_21_N-O-C-L.png`: Brier after each step of adding blocks in the order neighborhood → own position → covariates → leader ties, every model, main sample (3,800 surveyed non-leaders).
- `order_22_N-O-L-C.png`: Brier after each step of adding blocks in the order neighborhood → own position → leader ties → covariates, every model, main sample (3,800 surveyed non-leaders).
- `order_23_N-L-C-O.png`: Brier after each step of adding blocks in the order neighborhood → leader ties → covariates → own position, every model, main sample (3,800 surveyed non-leaders).
- `order_24_N-L-O-C.png`: Brier after each step of adding blocks in the order neighborhood → leader ties → own position → covariates, every model, main sample (3,800 surveyed non-leaders).

**Tables**
- `orders_table_main.csv / .md`: Pooled Brier after each step, for every order and model, main sample (3,800 surveyed non-leaders). Each step cell gives the feature set reached at that step and its Brier score.

## 03_selection

Which features the penalized models keep: counts per set, frequency per feature, channel × measure. Guide: `HOW_TO_READ.md`.

**Figures**
- `n_selected_main.png`: How many features each penalized model keeps in each set, main sample (3,800 surveyed non-leaders).
- `selection_top30_main.png`: Most frequently selected features (penalized models), full set, main sample (3,800 surveyed non-leaders).
- `selection_channel_measure_main.png`: Which channel and which network measure the elastic net keeps, main sample (3,800 surveyed non-leaders).
- `n_selected_all_nonleaders.png`: How many features each penalized model keeps in each set, comparison sample (8,441 non-leaders).
- `selection_top30_all_nonleaders.png`: Most frequently selected features (penalized models), full set, comparison sample (8,441 non-leaders).
- `selection_channel_measure_all_nonleaders.png`: Which channel and which network measure the elastic net keeps, comparison sample (8,441 non-leaders).

**Tables**
- `n_selected_main.csv / .md`: Mean number of features kept (over the 5 folds) by each penalized model in each set, main sample (3,800 surveyed non-leaders).
- `selection_frequency_full_main.csv / .md`: Share of the 5 folds in which each feature was kept, full set, main sample (3,800 surveyed non-leaders). Features never kept by any model are omitted.
- `selection_channel_measure_main.csv / .md`: Elastic net, share of folds each channel × measure was kept, full set, main sample (3,800 surveyed non-leaders).
- `selected_per_fold_by_channel_main.csv / .md`: Mean number of features kept per fold, by block and channel, full set, main sample (3,800 surveyed non-leaders).
- `n_selected_all_nonleaders.csv / .md`: Mean number of features kept (over the 5 folds) by each penalized model in each set, comparison sample (8,441 non-leaders).
- `selection_frequency_full_all_nonleaders.csv / .md`: Share of the 5 folds in which each feature was kept, full set, comparison sample (8,441 non-leaders). Features never kept by any model are omitted.
- `selection_channel_measure_all_nonleaders.csv / .md`: Elastic net, share of folds each channel × measure was kept, full set, comparison sample (8,441 non-leaders).
- `selected_per_fold_by_channel_all_nonleaders.csv / .md`: Mean number of features kept per fold, by block and channel, full set, comparison sample (8,441 non-leaders).
- `selection_across_sets_elastic_net_main.csv / .md`: Elastic net: how consistently each feature is kept across every set that contains it (and every fold), main sample (3,800 surveyed non-leaders).
- `selection_across_sets_elastic_net_all_nonleaders.csv / .md`: Elastic net: how consistently each feature is kept across every set that contains it (and every fold), comparison sample (8,441 non-leaders).

## 04_coefficients

Direction and size of the penalized models' coefficients (fold refits), with stability across folds. Guide: `HOW_TO_READ.md`.

**Figures**
- `coefficients_top30_elastic_net_main.png`: Direction and size of the elastic net's largest coefficients, with fold-to-fold range, main sample (3,800 surveyed non-leaders).
- `coefficients_top30_elastic_net_all_nonleaders.png`: Direction and size of the elastic net's largest coefficients, with fold-to-fold range, comparison sample (8,441 non-leaders).

**Tables**
- `coefficients_elastic_net_main.csv / .md`: Elastic net: standardized coefficients (per 1 SD of the feature, log-odds scale) across the 5 fold refits, full set, main sample (3,800 surveyed non-leaders). Descriptive: correlated features split the weight.
- `coefficients_by_channel_elastic_net_main.csv / .md`: Elastic net, by block and channel: sum of |mean coefficient| (size), number of features kept, and the sum of signed mean coefficients (net direction; positive = higher predicted take-up), main sample (3,800 surveyed non-leaders).
- `coefficients_lasso_cv_min_main.csv / .md`: Lasso (CV): standardized coefficients (per 1 SD of the feature, log-odds scale) across the 5 fold refits, full set, main sample (3,800 surveyed non-leaders). Descriptive: correlated features split the weight.
- `coefficients_relaxed_lasso_main.csv / .md`: Relaxed lasso: standardized coefficients (per 1 SD of the feature, log-odds scale) across the 5 fold refits, full set, main sample (3,800 surveyed non-leaders). Descriptive: correlated features split the weight.
- `coefficients_elastic_net_all_nonleaders.csv / .md`: Elastic net: standardized coefficients (per 1 SD of the feature, log-odds scale) across the 5 fold refits, full set, comparison sample (8,441 non-leaders). Descriptive: correlated features split the weight.
- `coefficients_by_channel_elastic_net_all_nonleaders.csv / .md`: Elastic net, by block and channel: sum of |mean coefficient| (size), number of features kept, and the sum of signed mean coefficients (net direction; positive = higher predicted take-up), comparison sample (8,441 non-leaders).
- `coefficients_lasso_cv_min_all_nonleaders.csv / .md`: Lasso (CV): standardized coefficients (per 1 SD of the feature, log-odds scale) across the 5 fold refits, full set, comparison sample (8,441 non-leaders). Descriptive: correlated features split the weight.
- `coefficients_relaxed_lasso_all_nonleaders.csv / .md`: Relaxed lasso: standardized coefficients (per 1 SD of the feature, log-odds scale) across the 5 fold refits, full set, comparison sample (8,441 non-leaders). Descriptive: correlated features split the weight.

## 05_importance

What the fitted models rely on: permutation importance by block, channel and measure; boosting SHAP; partial dependence. Guide: `HOW_TO_READ.md`.

**Figures**
- `permutation_block_main.png`: Which blocks the fitted models rely on (shuffle test on held-out villages), main sample (3,800 surveyed non-leaders).
- `permutation_block_all_nonleaders.png`: Which blocks the fitted models rely on (shuffle test on held-out villages), comparison sample (8,441 non-leaders).
- `permutation_channel_main.png`: Which channels the fitted models rely on (shuffle test on held-out villages), main sample (3,800 surveyed non-leaders).
- `permutation_channel_all_nonleaders.png`: Which channels the fitted models rely on (shuffle test on held-out villages), comparison sample (8,441 non-leaders).
- `permutation_measure_main.png`: Which measures the fitted models rely on (shuffle test on held-out villages), main sample (3,800 surveyed non-leaders).
- `permutation_measure_all_nonleaders.png`: Which measures the fitted models rely on (shuffle test on held-out villages), comparison sample (8,441 non-leaders).
- `shap_blocks_channels_main.png`: Boosting SHAP summed by block and by channel, main sample (3,800 surveyed non-leaders).
- `shap_summary_top15_main.png`: Each dot is a held-out household: how each top feature moves its predicted take-up, main sample (3,800 surveyed non-leaders).
- `shap_dependence_top6_main.png`: How the boosting contribution changes with each top feature's value, main sample (3,800 surveyed non-leaders).
- `shap_blocks_channels_all_nonleaders.png`: Boosting SHAP summed by block and by channel, comparison sample (8,441 non-leaders).
- `shap_summary_top15_all_nonleaders.png`: Each dot is a held-out household: how each top feature moves its predicted take-up, comparison sample (8,441 non-leaders).
- `shap_dependence_top6_all_nonleaders.png`: How the boosting contribution changes with each top feature's value, comparison sample (8,441 non-leaders).
- `partial_dependence_main.png`: Shape of the forest and boosting relationship for the top features, main sample (3,800 surveyed non-leaders).
- `partial_dependence_all_nonleaders.png`: Shape of the forest and boosting relationship for the top features, comparison sample (8,441 non-leaders).

**Tables**
- `permutation_block_main.csv / .md`: Permutation importance by block: rise in held-out Brier when all its columns are shuffled together (mean over 5 folds × 10 shuffles; higher = the model relies on it more; negative = shuffling it improved held-out predictions, so what the model learned from it does not carry over to new villages). This measures how much the fitted full-set model leans on a group, not what the group adds to prediction: a model without the group can do as well if other features substitute (compare 02_permutations), main sample (3,800 surveyed non-leaders).
- `permutation_block_all_nonleaders.csv / .md`: Permutation importance by block: rise in held-out Brier when all its columns are shuffled together (mean over 5 folds × 10 shuffles; higher = the model relies on it more; negative = shuffling it improved held-out predictions, so what the model learned from it does not carry over to new villages). This measures how much the fitted full-set model leans on a group, not what the group adds to prediction: a model without the group can do as well if other features substitute (compare 02_permutations), comparison sample (8,441 non-leaders).
- `permutation_channel_main.csv / .md`: Permutation importance by channel: rise in held-out Brier when all its columns are shuffled together (mean over 5 folds × 10 shuffles; higher = the model relies on it more; negative = shuffling it improved held-out predictions, so what the model learned from it does not carry over to new villages). This measures how much the fitted full-set model leans on a group, not what the group adds to prediction: a model without the group can do as well if other features substitute (compare 02_permutations), main sample (3,800 surveyed non-leaders).
- `permutation_channel_all_nonleaders.csv / .md`: Permutation importance by channel: rise in held-out Brier when all its columns are shuffled together (mean over 5 folds × 10 shuffles; higher = the model relies on it more; negative = shuffling it improved held-out predictions, so what the model learned from it does not carry over to new villages). This measures how much the fitted full-set model leans on a group, not what the group adds to prediction: a model without the group can do as well if other features substitute (compare 02_permutations), comparison sample (8,441 non-leaders).
- `permutation_measure_main.csv / .md`: Permutation importance by measure: rise in held-out Brier when all its columns are shuffled together (mean over 5 folds × 10 shuffles; higher = the model relies on it more; negative = shuffling it improved held-out predictions, so what the model learned from it does not carry over to new villages). This measures how much the fitted full-set model leans on a group, not what the group adds to prediction: a model without the group can do as well if other features substitute (compare 02_permutations), main sample (3,800 surveyed non-leaders).
- `permutation_measure_all_nonleaders.csv / .md`: Permutation importance by measure: rise in held-out Brier when all its columns are shuffled together (mean over 5 folds × 10 shuffles; higher = the model relies on it more; negative = shuffling it improved held-out predictions, so what the model learned from it does not carry over to new villages). This measures how much the fitted full-set model leans on a group, not what the group adds to prediction: a model without the group can do as well if other features substitute (compare 02_permutations), comparison sample (8,441 non-leaders).
- `shap_by_feature_boosting_main.csv / .md`: Boosting: mean absolute SHAP value (log-odds) per feature on held-out households, main sample (3,800 surveyed non-leaders). Caution: these describe the full-set boosting model, which predicts worse than boosting on covariates alone, so large SHAP values for network features partly reflect fitting noise.
- `shap_by_block_boosting_main.csv / .md`: Boosting: mean over households of |sum of SHAP values| within each block, main sample (3,800 surveyed non-leaders). Caution: these describe the full-set boosting model, which predicts worse than boosting on covariates alone, so large SHAP values for network features partly reflect fitting noise.
- `shap_by_channel_boosting_main.csv / .md`: Boosting: mean over households of |sum of SHAP values| within each channel (channels only; covariates and neighborhood are not channels), main sample (3,800 surveyed non-leaders). Caution: these describe the full-set boosting model, which predicts worse than boosting on covariates alone, so large SHAP values for network features partly reflect fitting noise.
- `shap_by_feature_boosting_all_nonleaders.csv / .md`: Boosting: mean absolute SHAP value (log-odds) per feature on held-out households, comparison sample (8,441 non-leaders). Caution: these describe the full-set boosting model, which predicts worse than boosting on covariates alone, so large SHAP values for network features partly reflect fitting noise.
- `shap_by_block_boosting_all_nonleaders.csv / .md`: Boosting: mean over households of |sum of SHAP values| within each block, comparison sample (8,441 non-leaders). Caution: these describe the full-set boosting model, which predicts worse than boosting on covariates alone, so large SHAP values for network features partly reflect fitting noise.
- `shap_by_channel_boosting_all_nonleaders.csv / .md`: Boosting: mean over households of |sum of SHAP values| within each channel (channels only; covariates and neighborhood are not channels), comparison sample (8,441 non-leaders). Caution: these describe the full-set boosting model, which predicts worse than boosting on covariates alone, so large SHAP values for network features partly reflect fitting noise.
- `partial_dependence_main.csv / .md`: Partial dependence: mean predicted take-up when the feature is set to each value for every held-out household, on one grid shared by all folds; mean and range over the 5 fold models, main sample (3,800 surveyed non-leaders).
- `partial_dependence_all_nonleaders.csv / .md`: Partial dependence: mean predicted take-up when the feature is set to each value for every held-out household, on one grid shared by all folds; mean and range over the 5 fold models, comparison sample (8,441 non-leaders).

## 06_tuning

The tuned settings chosen in each fold, and whether they sit at a grid edge. Guide: `HOW_TO_READ.md`.

**Tables**
- `tuning_random_forest_main.csv / .md`: Random forest: setting chosen in each of the 5 outer folds (comma-separated, fold 0-4), main sample (3,800 surveyed non-leaders).
- `tuning_random_forest_all_nonleaders.csv / .md`: Random forest: setting chosen in each of the 5 outer folds (comma-separated, fold 0-4), comparison sample (8,441 non-leaders).
- `tuning_boosting_main.csv / .md`: Boosting: setting chosen in each of the 5 outer folds (comma-separated, fold 0-4), main sample (3,800 surveyed non-leaders).
- `tuning_boosting_all_nonleaders.csv / .md`: Boosting: setting chosen in each of the 5 outer folds (comma-separated, fold 0-4), comparison sample (8,441 non-leaders).
- `tuning_elastic_net_main.csv / .md`: Elastic net: setting chosen in each of the 5 outer folds (comma-separated, fold 0-4), main sample (3,800 surveyed non-leaders).
- `tuning_elastic_net_all_nonleaders.csv / .md`: Elastic net: setting chosen in each of the 5 outer folds (comma-separated, fold 0-4), comparison sample (8,441 non-leaders).
- `tuning_lasso_cv_min_main.csv / .md`: Lasso (CV): setting chosen in each of the 5 outer folds (comma-separated, fold 0-4), main sample (3,800 surveyed non-leaders).
- `tuning_lasso_cv_min_all_nonleaders.csv / .md`: Lasso (CV): setting chosen in each of the 5 outer folds (comma-separated, fold 0-4), comparison sample (8,441 non-leaders).
- `tuning_lasso_cv_1se_main.csv / .md`: Lasso (1-SE): setting chosen in each of the 5 outer folds (comma-separated, fold 0-4), main sample (3,800 surveyed non-leaders).
- `tuning_lasso_cv_1se_all_nonleaders.csv / .md`: Lasso (1-SE): setting chosen in each of the 5 outer folds (comma-separated, fold 0-4), comparison sample (8,441 non-leaders).
- `tuning_relaxed_lasso_main.csv / .md`: Relaxed lasso: setting chosen in each of the 5 outer folds (comma-separated, fold 0-4), main sample (3,800 surveyed non-leaders).
- `tuning_relaxed_lasso_all_nonleaders.csv / .md`: Relaxed lasso: setting chosen in each of the 5 outer folds (comma-separated, fold 0-4), comparison sample (8,441 non-leaders).
- `tuning_plugin_lasso_main.csv / .md`: Plug-in lasso: setting chosen in each of the 5 outer folds (comma-separated, fold 0-4), main sample (3,800 surveyed non-leaders).
- `tuning_plugin_lasso_all_nonleaders.csv / .md`: Plug-in lasso: setting chosen in each of the 5 outer folds (comma-separated, fold 0-4), comparison sample (8,441 non-leaders).
- `grid_edge_flags.csv / .md`: How often a tuned setting sits at the edge of its grid (a sign the grid may be too narrow). For λ, index 0 = largest λ (nothing kept), 29 = smallest.

## 07_predictions

The predictions themselves: calibration, distributions by outcome, top-share lift, agreement between models. Guide: `HOW_TO_READ.md`.

**Figures**
- `calibration_main.png`: Are predicted probabilities right on average? Deciles of the prediction, full set, main sample (3,800 surveyed non-leaders).
- `prediction_distributions_main.png`: How well the predictions separate takers from non-takers, full set, main sample (3,800 surveyed non-leaders).
- `strip_elastic_net_main.png`: Each dot a household: elastic-net prediction, split by actual take-up, main sample (3,800 surveyed non-leaders).
- `lift_main.png`: How much higher take-up is among the top-predicted households, main sample (3,800 surveyed non-leaders).
- `model_agreement_main.png`: Rank correlation of predictions across models and feature sets, main sample (3,800 surveyed non-leaders).
- `calibration_all_nonleaders.png`: Are predicted probabilities right on average? Deciles of the prediction, full set, comparison sample (8,441 non-leaders).
- `prediction_distributions_all_nonleaders.png`: How well the predictions separate takers from non-takers, full set, comparison sample (8,441 non-leaders).
- `strip_elastic_net_all_nonleaders.png`: Each dot a household: elastic-net prediction, split by actual take-up, comparison sample (8,441 non-leaders).
- `lift_all_nonleaders.png`: How much higher take-up is among the top-predicted households, comparison sample (8,441 non-leaders).
- `model_agreement_all_nonleaders.png`: Rank correlation of predictions across models and feature sets, comparison sample (8,441 non-leaders).

**Tables**
- `calibration_main.csv / .md`: Calibration table: mean predicted vs observed take-up by decile, full set, main sample (3,800 surveyed non-leaders).
- `lift_main.csv / .md`: Take-up among the households with the highest predictions (top 10/20/30%, pooled over held-out folds), main sample (3,800 surveyed non-leaders). Lift = top take-up / overall. Households tied at the cutoff are counted fractionally.
- `model_agreement_main.csv / .md`: Rank (Spearman) correlation of held-out predictions between models and sets (C vs full), main sample (3,800 surveyed non-leaders).
- `calibration_all_nonleaders.csv / .md`: Calibration table: mean predicted vs observed take-up by decile, full set, comparison sample (8,441 non-leaders).
- `lift_all_nonleaders.csv / .md`: Take-up among the households with the highest predictions (top 10/20/30%, pooled over held-out folds), comparison sample (8,441 non-leaders). Lift = top take-up / overall. Households tied at the cutoff are counted fractionally.
- `model_agreement_all_nonleaders.csv / .md`: Rank (Spearman) correlation of held-out predictions between models and sets (C vs full), comparison sample (8,441 non-leaders).

## 08_where_and_whom

Where and for whom the models work: by village, within-village ranking, by subgroup. Guide: `HOW_TO_READ.md`.

**Figures**
- `by_village_main.png`: Village-level calibration and village-by-village gain over the base rate, main sample (3,800 surveyed non-leaders).
- `within_village_auc_main.png`: Within-village AUC for every held-out village, covariates only vs full set, main sample (3,800 surveyed non-leaders).
- `by_subgroup_main.png`: Calibration by caste, religion, degree and leader distance (elastic net), main sample (3,800 surveyed non-leaders).
- `by_village_all_nonleaders.png`: Village-level calibration and village-by-village gain over the base rate, comparison sample (8,441 non-leaders).
- `within_village_auc_all_nonleaders.png`: Within-village AUC for every held-out village, covariates only vs full set, comparison sample (8,441 non-leaders).
- `by_subgroup_all_nonleaders.png`: Calibration by caste, religion, degree and leader distance (elastic net), comparison sample (8,441 non-leaders).

**Tables**
- `by_village_main.csv / .md`: Scores for each held-out village (each village predicted once, while its fold was held out), main sample (3,800 surveyed non-leaders).
- `within_village_auc_main.csv / .md`: Ranking inside villages: AUC computed separately in each village, against the pooled AUC, main sample (3,800 surveyed non-leaders).
- `by_subgroup_main.csv / .md`: Scores and calibration by subgroup, full set, main sample (3,800 surveyed non-leaders). Groups are descriptive; small groups are noisy.
- `by_village_all_nonleaders.csv / .md`: Scores for each held-out village (each village predicted once, while its fold was held out), comparison sample (8,441 non-leaders).
- `within_village_auc_all_nonleaders.csv / .md`: Ranking inside villages: AUC computed separately in each village, against the pooled AUC, comparison sample (8,441 non-leaders).
- `by_subgroup_all_nonleaders.csv / .md`: Scores and calibration by subgroup, full set, comparison sample (8,441 non-leaders). Groups are descriptive; small groups are noisy.

## 09_learning_curve

Whether more training villages would help. Guide: `HOW_TO_READ.md`.

**Figures**
- `learning_curve.png`: Would more villages help? Gain over the base rate as the training set grows.

**Tables**
- `learning_curve.csv / .md`: Elastic net trained on 25/50/75/100% of each outer fold's training villages (re-tuned each time; one random draw of villages per share), scored on the same held-out folds; mean and range over the 5 folds.

## 10_sample

Facts about the sample that shape the methods: leader steps by channel, degree, village take-up, rare columns, feature counts. Guide: `HOW_TO_READ.md`.

**Figures**
- `leader_steps_by_channel_main.png`: How close households are to a leader through each type of tie (the combined row shows the near-universal access), main sample (3,800 surveyed non-leaders).
- `degree_by_channel_main.png`: How many ties households have of each type, main sample (3,800 surveyed non-leaders).
- `takeup_by_village_main.png`: How much take-up varies between villages, main sample (3,800 surveyed non-leaders).
- `leader_steps_by_channel_all_nonleaders.png`: How close households are to a leader through each type of tie (the combined row shows the near-universal access), comparison sample (8,441 non-leaders).
- `degree_by_channel_all_nonleaders.png`: How many ties households have of each type, comparison sample (8,441 non-leaders).
- `takeup_by_village_all_nonleaders.png`: How much take-up varies between villages, comparison sample (8,441 non-leaders).

**Tables**
- `leader_steps_by_channel_main.csv / .md`: Share of households 1, 2, 3+ steps from the nearest leader, or with no path, by channel, main sample (3,800 surveyed non-leaders).
- `degree_by_channel_main.csv / .md`: Number of ties (degree) by channel, main sample (3,800 surveyed non-leaders).
- `takeup_by_village_main.csv / .md`: Take-up and size of each village, main sample (3,800 surveyed non-leaders).
- `constant_and_rare_columns_main.csv / .md`: Features that are constant or nearly so (fewer than 50 households away from the most common value), main sample (3,800 surveyed non-leaders).
- `leader_steps_by_channel_all_nonleaders.csv / .md`: Share of households 1, 2, 3+ steps from the nearest leader, or with no path, by channel, comparison sample (8,441 non-leaders).
- `degree_by_channel_all_nonleaders.csv / .md`: Number of ties (degree) by channel, comparison sample (8,441 non-leaders).
- `takeup_by_village_all_nonleaders.csv / .md`: Take-up and size of each village, comparison sample (8,441 non-leaders).
- `constant_and_rare_columns_all_nonleaders.csv / .md`: Features that are constant or nearly so (fewer than 50 households away from the most common value), comparison sample (8,441 non-leaders).
- `feature_counts.csv / .md`: Number of features in each block and the full set (combined layer left out of own position and leader ties).
- `feature_counts_by_set.csv / .md`: Number of features in each of the 15 feature sets.

## 11_old_vs_new

The run with the combined layer against the channels-only run. Guide: `HOW_TO_READ.md`.

**Figures**
- `old_vs_new.png`: Full-set Brier with and without the combined layer, per model.

**Tables**
- `old_vs_new.csv / .md`: The combined-layer run (2026-12-05, nested B1-B4) against the channels-only run (2026-12-07). C and old B1 are the same features and folds, so they should match.

## by_model/boosting

The same kinds of figures for one model only. Guide: `HOW_TO_READ.md`.

**Figures**
- `brier_by_set_main.png`: Boosting: pooled Brier for all 15 feature sets, with base-rate and village-oracle lines, main sample (3,800 surveyed non-leaders).
- `block_shares_main.png`: Boosting: each block's order-averaged added value, with each fold as a dot, main sample (3,800 surveyed non-leaders).
- `value_by_position_main.png`: Boosting: added value of each block when added 1st to 4th, main sample (3,800 surveyed non-leaders).
- `lattice_main.png`: Boosting: the gain from adding each block to every set that lacks it, main sample (3,800 surveyed non-leaders).
- `calibration_main.png`: Boosting: calibration by decile of the prediction, C and full set, main sample (3,800 surveyed non-leaders).
- `prediction_distributions_main.png`: Boosting: histograms of predictions by actual take-up, full set, main sample (3,800 surveyed non-leaders).
- `strip_main.png`: Boosting: each household's prediction, split by actual take-up, main sample (3,800 surveyed non-leaders).
- `lift_main.png`: Boosting: take-up among the top 10/20/30% of predictions, C (light) and full set (dark), main sample (3,800 surveyed non-leaders).
- `by_village_main.png`: Boosting: village-level calibration and gain over the base rate in each village, main sample (3,800 surveyed non-leaders).
- `within_village_auc_main.png`: Boosting: within-village AUC for each held-out village, C vs full set, main sample (3,800 surveyed non-leaders).
- `by_subgroup_main.png`: Boosting: calibration by caste, religion and degree, full set, main sample (3,800 surveyed non-leaders).
- `permutation_main.png`: Boosting: permutation importance by block and by channel, with fold ranges, main sample (3,800 surveyed non-leaders).
- `brier_by_set_all_nonleaders.png`: Boosting: pooled Brier for all 15 feature sets, with base-rate and village-oracle lines, comparison sample (8,441 non-leaders).
- `block_shares_all_nonleaders.png`: Boosting: each block's order-averaged added value, with each fold as a dot, comparison sample (8,441 non-leaders).
- `value_by_position_all_nonleaders.png`: Boosting: added value of each block when added 1st to 4th, comparison sample (8,441 non-leaders).
- `lattice_all_nonleaders.png`: Boosting: the gain from adding each block to every set that lacks it, comparison sample (8,441 non-leaders).
- `calibration_all_nonleaders.png`: Boosting: calibration by decile of the prediction, C and full set, comparison sample (8,441 non-leaders).
- `prediction_distributions_all_nonleaders.png`: Boosting: histograms of predictions by actual take-up, full set, comparison sample (8,441 non-leaders).
- `strip_all_nonleaders.png`: Boosting: each household's prediction, split by actual take-up, comparison sample (8,441 non-leaders).
- `lift_all_nonleaders.png`: Boosting: take-up among the top 10/20/30% of predictions, C (light) and full set (dark), comparison sample (8,441 non-leaders).
- `by_village_all_nonleaders.png`: Boosting: village-level calibration and gain over the base rate in each village, comparison sample (8,441 non-leaders).
- `within_village_auc_all_nonleaders.png`: Boosting: within-village AUC for each held-out village, C vs full set, comparison sample (8,441 non-leaders).
- `by_subgroup_all_nonleaders.png`: Boosting: calibration by caste, religion and degree, full set, comparison sample (8,441 non-leaders).
- `permutation_all_nonleaders.png`: Boosting: permutation importance by block and by channel, with fold ranges, comparison sample (8,441 non-leaders).
- `shap_dependence_top6_main.png`: (copy of 05_importance/shap_dependence_top6_main.png) Boosting SHAP, main sample (3,800 surveyed non-leaders).
- `shap_blocks_channels_main.png`: (copy of 05_importance/shap_blocks_channels_main.png) Boosting SHAP, main sample (3,800 surveyed non-leaders).
- `shap_summary_top15_main.png`: (copy of 05_importance/shap_summary_top15_main.png) Boosting SHAP, main sample (3,800 surveyed non-leaders).
- `partial_dependence_main.png`: Boosting: shape of the fitted relationship for the top features, main sample (3,800 surveyed non-leaders).
- `shap_blocks_channels_all_nonleaders.png`: (copy of 05_importance/shap_blocks_channels_all_nonleaders.png) Boosting SHAP, comparison sample (8,441 non-leaders).
- `shap_summary_top15_all_nonleaders.png`: (copy of 05_importance/shap_summary_top15_all_nonleaders.png) Boosting SHAP, comparison sample (8,441 non-leaders).
- `shap_dependence_top6_all_nonleaders.png`: (copy of 05_importance/shap_dependence_top6_all_nonleaders.png) Boosting SHAP, comparison sample (8,441 non-leaders).
- `partial_dependence_all_nonleaders.png`: Boosting: shape of the fitted relationship for the top features, comparison sample (8,441 non-leaders).

**Tables**
- `scores_by_set_main.csv / .md`: Boosting: pooled Brier, gain over the base rate (0.1538) and fold range for every feature set, main sample (3,800 surveyed non-leaders).
- `lift_main.csv / .md`: Boosting: take-up among the highest-predicted households (ties counted fractionally), main sample (3,800 surveyed non-leaders).
- `by_village_main.csv / .md`: Boosting, full set: each held-out village's size, actual and mean predicted take-up, gain over the base rate, and within-village AUC, main sample (3,800 surveyed non-leaders).
- `scores_by_set_all_nonleaders.csv / .md`: Boosting: pooled Brier, gain over the base rate (0.1444) and fold range for every feature set, comparison sample (8,441 non-leaders).
- `lift_all_nonleaders.csv / .md`: Boosting: take-up among the highest-predicted households (ties counted fractionally), comparison sample (8,441 non-leaders).
- `by_village_all_nonleaders.csv / .md`: Boosting, full set: each held-out village's size, actual and mean predicted take-up, gain over the base rate, and within-village AUC, comparison sample (8,441 non-leaders).
- `tuning.csv / .md`: Boosting: setting chosen in each of the 5 outer folds (fold 0-4), per sample and feature set.

## by_model/boosting/orders_all_nonleaders

The same kinds of figures for one model only. Guide: `HOW_TO_READ.md`.

**Figures**
- `order_01_C-O-L-N.png`: Boosting: Brier after each step of the order covariates → own position → leader ties → neighborhood, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_02_C-O-N-L.png`: Boosting: Brier after each step of the order covariates → own position → neighborhood → leader ties, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_03_C-L-O-N.png`: Boosting: Brier after each step of the order covariates → leader ties → own position → neighborhood, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_04_C-L-N-O.png`: Boosting: Brier after each step of the order covariates → leader ties → neighborhood → own position, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_05_C-N-O-L.png`: Boosting: Brier after each step of the order covariates → neighborhood → own position → leader ties, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_06_C-N-L-O.png`: Boosting: Brier after each step of the order covariates → neighborhood → leader ties → own position, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_07_O-C-L-N.png`: Boosting: Brier after each step of the order own position → covariates → leader ties → neighborhood, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_08_O-C-N-L.png`: Boosting: Brier after each step of the order own position → covariates → neighborhood → leader ties, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_09_O-L-C-N.png`: Boosting: Brier after each step of the order own position → leader ties → covariates → neighborhood, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_10_O-L-N-C.png`: Boosting: Brier after each step of the order own position → leader ties → neighborhood → covariates, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_11_O-N-C-L.png`: Boosting: Brier after each step of the order own position → neighborhood → covariates → leader ties, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_12_O-N-L-C.png`: Boosting: Brier after each step of the order own position → neighborhood → leader ties → covariates, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_13_L-C-O-N.png`: Boosting: Brier after each step of the order leader ties → covariates → own position → neighborhood, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_14_L-C-N-O.png`: Boosting: Brier after each step of the order leader ties → covariates → neighborhood → own position, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_15_L-O-C-N.png`: Boosting: Brier after each step of the order leader ties → own position → covariates → neighborhood, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_16_L-O-N-C.png`: Boosting: Brier after each step of the order leader ties → own position → neighborhood → covariates, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_17_L-N-C-O.png`: Boosting: Brier after each step of the order leader ties → neighborhood → covariates → own position, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_18_L-N-O-C.png`: Boosting: Brier after each step of the order leader ties → neighborhood → own position → covariates, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_19_N-C-O-L.png`: Boosting: Brier after each step of the order neighborhood → covariates → own position → leader ties, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_20_N-C-L-O.png`: Boosting: Brier after each step of the order neighborhood → covariates → leader ties → own position, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_21_N-O-C-L.png`: Boosting: Brier after each step of the order neighborhood → own position → covariates → leader ties, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_22_N-O-L-C.png`: Boosting: Brier after each step of the order neighborhood → own position → leader ties → covariates, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_23_N-L-C-O.png`: Boosting: Brier after each step of the order neighborhood → leader ties → covariates → own position, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_24_N-L-O-C.png`: Boosting: Brier after each step of the order neighborhood → leader ties → own position → covariates, pooled and fold by fold, comparison sample (8,441 non-leaders).

## by_model/boosting/orders_main

The same kinds of figures for one model only. Guide: `HOW_TO_READ.md`.

**Figures**
- `order_01_C-O-L-N.png`: Boosting: Brier after each step of the order covariates → own position → leader ties → neighborhood, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_02_C-O-N-L.png`: Boosting: Brier after each step of the order covariates → own position → neighborhood → leader ties, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_03_C-L-O-N.png`: Boosting: Brier after each step of the order covariates → leader ties → own position → neighborhood, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_04_C-L-N-O.png`: Boosting: Brier after each step of the order covariates → leader ties → neighborhood → own position, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_05_C-N-O-L.png`: Boosting: Brier after each step of the order covariates → neighborhood → own position → leader ties, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_06_C-N-L-O.png`: Boosting: Brier after each step of the order covariates → neighborhood → leader ties → own position, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_07_O-C-L-N.png`: Boosting: Brier after each step of the order own position → covariates → leader ties → neighborhood, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_08_O-C-N-L.png`: Boosting: Brier after each step of the order own position → covariates → neighborhood → leader ties, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_09_O-L-C-N.png`: Boosting: Brier after each step of the order own position → leader ties → covariates → neighborhood, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_10_O-L-N-C.png`: Boosting: Brier after each step of the order own position → leader ties → neighborhood → covariates, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_11_O-N-C-L.png`: Boosting: Brier after each step of the order own position → neighborhood → covariates → leader ties, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_12_O-N-L-C.png`: Boosting: Brier after each step of the order own position → neighborhood → leader ties → covariates, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_13_L-C-O-N.png`: Boosting: Brier after each step of the order leader ties → covariates → own position → neighborhood, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_14_L-C-N-O.png`: Boosting: Brier after each step of the order leader ties → covariates → neighborhood → own position, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_15_L-O-C-N.png`: Boosting: Brier after each step of the order leader ties → own position → covariates → neighborhood, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_16_L-O-N-C.png`: Boosting: Brier after each step of the order leader ties → own position → neighborhood → covariates, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_17_L-N-C-O.png`: Boosting: Brier after each step of the order leader ties → neighborhood → covariates → own position, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_18_L-N-O-C.png`: Boosting: Brier after each step of the order leader ties → neighborhood → own position → covariates, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_19_N-C-O-L.png`: Boosting: Brier after each step of the order neighborhood → covariates → own position → leader ties, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_20_N-C-L-O.png`: Boosting: Brier after each step of the order neighborhood → covariates → leader ties → own position, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_21_N-O-C-L.png`: Boosting: Brier after each step of the order neighborhood → own position → covariates → leader ties, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_22_N-O-L-C.png`: Boosting: Brier after each step of the order neighborhood → own position → leader ties → covariates, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_23_N-L-C-O.png`: Boosting: Brier after each step of the order neighborhood → leader ties → covariates → own position, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_24_N-L-O-C.png`: Boosting: Brier after each step of the order neighborhood → leader ties → own position → covariates, pooled and fold by fold, main sample (3,800 surveyed non-leaders).

## by_model/elastic_net

The same kinds of figures for one model only. Guide: `HOW_TO_READ.md`.

**Figures**
- `brier_by_set_main.png`: Elastic net: pooled Brier for all 15 feature sets, with base-rate and village-oracle lines, main sample (3,800 surveyed non-leaders).
- `block_shares_main.png`: Elastic net: each block's order-averaged added value, with each fold as a dot, main sample (3,800 surveyed non-leaders).
- `value_by_position_main.png`: Elastic net: added value of each block when added 1st to 4th, main sample (3,800 surveyed non-leaders).
- `lattice_main.png`: Elastic net: the gain from adding each block to every set that lacks it, main sample (3,800 surveyed non-leaders).
- `calibration_main.png`: Elastic net: calibration by decile of the prediction, C and full set, main sample (3,800 surveyed non-leaders).
- `prediction_distributions_main.png`: Elastic net: histograms of predictions by actual take-up, full set, main sample (3,800 surveyed non-leaders).
- `strip_main.png`: Elastic net: each household's prediction, split by actual take-up, main sample (3,800 surveyed non-leaders).
- `lift_main.png`: Elastic net: take-up among the top 10/20/30% of predictions, C (light) and full set (dark), main sample (3,800 surveyed non-leaders).
- `by_village_main.png`: Elastic net: village-level calibration and gain over the base rate in each village, main sample (3,800 surveyed non-leaders).
- `within_village_auc_main.png`: Elastic net: within-village AUC for each held-out village, C vs full set, main sample (3,800 surveyed non-leaders).
- `by_subgroup_main.png`: Elastic net: calibration by caste, religion and degree, full set, main sample (3,800 surveyed non-leaders).
- `selection_top30_main.png`: Elastic net: the most frequently kept features, full set, main sample (3,800 surveyed non-leaders).
- `selection_channel_measure_main.png`: Elastic net: which tie type and network measure are kept, main sample (3,800 surveyed non-leaders).
- `coefficients_top30_main.png`: Elastic net: direction and size of the largest coefficients with fold range, main sample (3,800 surveyed non-leaders).
- `permutation_main.png`: Elastic net: permutation importance by block and by channel, with fold ranges, main sample (3,800 surveyed non-leaders).
- `brier_by_set_all_nonleaders.png`: Elastic net: pooled Brier for all 15 feature sets, with base-rate and village-oracle lines, comparison sample (8,441 non-leaders).
- `block_shares_all_nonleaders.png`: Elastic net: each block's order-averaged added value, with each fold as a dot, comparison sample (8,441 non-leaders).
- `value_by_position_all_nonleaders.png`: Elastic net: added value of each block when added 1st to 4th, comparison sample (8,441 non-leaders).
- `lattice_all_nonleaders.png`: Elastic net: the gain from adding each block to every set that lacks it, comparison sample (8,441 non-leaders).
- `calibration_all_nonleaders.png`: Elastic net: calibration by decile of the prediction, C and full set, comparison sample (8,441 non-leaders).
- `prediction_distributions_all_nonleaders.png`: Elastic net: histograms of predictions by actual take-up, full set, comparison sample (8,441 non-leaders).
- `strip_all_nonleaders.png`: Elastic net: each household's prediction, split by actual take-up, comparison sample (8,441 non-leaders).
- `lift_all_nonleaders.png`: Elastic net: take-up among the top 10/20/30% of predictions, C (light) and full set (dark), comparison sample (8,441 non-leaders).
- `by_village_all_nonleaders.png`: Elastic net: village-level calibration and gain over the base rate in each village, comparison sample (8,441 non-leaders).
- `within_village_auc_all_nonleaders.png`: Elastic net: within-village AUC for each held-out village, C vs full set, comparison sample (8,441 non-leaders).
- `by_subgroup_all_nonleaders.png`: Elastic net: calibration by caste, religion and degree, full set, comparison sample (8,441 non-leaders).
- `selection_top30_all_nonleaders.png`: Elastic net: the most frequently kept features, full set, comparison sample (8,441 non-leaders).
- `selection_channel_measure_all_nonleaders.png`: Elastic net: which tie type and network measure are kept, comparison sample (8,441 non-leaders).
- `coefficients_top30_all_nonleaders.png`: Elastic net: direction and size of the largest coefficients with fold range, comparison sample (8,441 non-leaders).
- `permutation_all_nonleaders.png`: Elastic net: permutation importance by block and by channel, with fold ranges, comparison sample (8,441 non-leaders).
- `learning_curve.png`: (copy of 09_learning_curve/learning_curve.png) Elastic-net learning curve.

**Tables**
- `scores_by_set_main.csv / .md`: Elastic net: pooled Brier, gain over the base rate (0.1538) and fold range for every feature set, main sample (3,800 surveyed non-leaders).
- `lift_main.csv / .md`: Elastic net: take-up among the highest-predicted households (ties counted fractionally), main sample (3,800 surveyed non-leaders).
- `by_village_main.csv / .md`: Elastic net, full set: each held-out village's size, actual and mean predicted take-up, gain over the base rate, and within-village AUC, main sample (3,800 surveyed non-leaders).
- `scores_by_set_all_nonleaders.csv / .md`: Elastic net: pooled Brier, gain over the base rate (0.1444) and fold range for every feature set, comparison sample (8,441 non-leaders).
- `lift_all_nonleaders.csv / .md`: Elastic net: take-up among the highest-predicted households (ties counted fractionally), comparison sample (8,441 non-leaders).
- `by_village_all_nonleaders.csv / .md`: Elastic net, full set: each held-out village's size, actual and mean predicted take-up, gain over the base rate, and within-village AUC, comparison sample (8,441 non-leaders).
- `tuning.csv / .md`: Elastic net: setting chosen in each of the 5 outer folds (fold 0-4), per sample and feature set.

## by_model/elastic_net/orders_all_nonleaders

The same kinds of figures for one model only. Guide: `HOW_TO_READ.md`.

**Figures**
- `order_01_C-O-L-N.png`: Elastic net: Brier after each step of the order covariates → own position → leader ties → neighborhood, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_02_C-O-N-L.png`: Elastic net: Brier after each step of the order covariates → own position → neighborhood → leader ties, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_03_C-L-O-N.png`: Elastic net: Brier after each step of the order covariates → leader ties → own position → neighborhood, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_04_C-L-N-O.png`: Elastic net: Brier after each step of the order covariates → leader ties → neighborhood → own position, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_05_C-N-O-L.png`: Elastic net: Brier after each step of the order covariates → neighborhood → own position → leader ties, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_06_C-N-L-O.png`: Elastic net: Brier after each step of the order covariates → neighborhood → leader ties → own position, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_07_O-C-L-N.png`: Elastic net: Brier after each step of the order own position → covariates → leader ties → neighborhood, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_08_O-C-N-L.png`: Elastic net: Brier after each step of the order own position → covariates → neighborhood → leader ties, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_09_O-L-C-N.png`: Elastic net: Brier after each step of the order own position → leader ties → covariates → neighborhood, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_10_O-L-N-C.png`: Elastic net: Brier after each step of the order own position → leader ties → neighborhood → covariates, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_11_O-N-C-L.png`: Elastic net: Brier after each step of the order own position → neighborhood → covariates → leader ties, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_12_O-N-L-C.png`: Elastic net: Brier after each step of the order own position → neighborhood → leader ties → covariates, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_13_L-C-O-N.png`: Elastic net: Brier after each step of the order leader ties → covariates → own position → neighborhood, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_14_L-C-N-O.png`: Elastic net: Brier after each step of the order leader ties → covariates → neighborhood → own position, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_15_L-O-C-N.png`: Elastic net: Brier after each step of the order leader ties → own position → covariates → neighborhood, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_16_L-O-N-C.png`: Elastic net: Brier after each step of the order leader ties → own position → neighborhood → covariates, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_17_L-N-C-O.png`: Elastic net: Brier after each step of the order leader ties → neighborhood → covariates → own position, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_18_L-N-O-C.png`: Elastic net: Brier after each step of the order leader ties → neighborhood → own position → covariates, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_19_N-C-O-L.png`: Elastic net: Brier after each step of the order neighborhood → covariates → own position → leader ties, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_20_N-C-L-O.png`: Elastic net: Brier after each step of the order neighborhood → covariates → leader ties → own position, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_21_N-O-C-L.png`: Elastic net: Brier after each step of the order neighborhood → own position → covariates → leader ties, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_22_N-O-L-C.png`: Elastic net: Brier after each step of the order neighborhood → own position → leader ties → covariates, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_23_N-L-C-O.png`: Elastic net: Brier after each step of the order neighborhood → leader ties → covariates → own position, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_24_N-L-O-C.png`: Elastic net: Brier after each step of the order neighborhood → leader ties → own position → covariates, pooled and fold by fold, comparison sample (8,441 non-leaders).

## by_model/elastic_net/orders_main

The same kinds of figures for one model only. Guide: `HOW_TO_READ.md`.

**Figures**
- `order_01_C-O-L-N.png`: Elastic net: Brier after each step of the order covariates → own position → leader ties → neighborhood, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_02_C-O-N-L.png`: Elastic net: Brier after each step of the order covariates → own position → neighborhood → leader ties, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_03_C-L-O-N.png`: Elastic net: Brier after each step of the order covariates → leader ties → own position → neighborhood, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_04_C-L-N-O.png`: Elastic net: Brier after each step of the order covariates → leader ties → neighborhood → own position, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_05_C-N-O-L.png`: Elastic net: Brier after each step of the order covariates → neighborhood → own position → leader ties, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_06_C-N-L-O.png`: Elastic net: Brier after each step of the order covariates → neighborhood → leader ties → own position, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_07_O-C-L-N.png`: Elastic net: Brier after each step of the order own position → covariates → leader ties → neighborhood, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_08_O-C-N-L.png`: Elastic net: Brier after each step of the order own position → covariates → neighborhood → leader ties, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_09_O-L-C-N.png`: Elastic net: Brier after each step of the order own position → leader ties → covariates → neighborhood, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_10_O-L-N-C.png`: Elastic net: Brier after each step of the order own position → leader ties → neighborhood → covariates, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_11_O-N-C-L.png`: Elastic net: Brier after each step of the order own position → neighborhood → covariates → leader ties, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_12_O-N-L-C.png`: Elastic net: Brier after each step of the order own position → neighborhood → leader ties → covariates, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_13_L-C-O-N.png`: Elastic net: Brier after each step of the order leader ties → covariates → own position → neighborhood, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_14_L-C-N-O.png`: Elastic net: Brier after each step of the order leader ties → covariates → neighborhood → own position, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_15_L-O-C-N.png`: Elastic net: Brier after each step of the order leader ties → own position → covariates → neighborhood, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_16_L-O-N-C.png`: Elastic net: Brier after each step of the order leader ties → own position → neighborhood → covariates, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_17_L-N-C-O.png`: Elastic net: Brier after each step of the order leader ties → neighborhood → covariates → own position, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_18_L-N-O-C.png`: Elastic net: Brier after each step of the order leader ties → neighborhood → own position → covariates, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_19_N-C-O-L.png`: Elastic net: Brier after each step of the order neighborhood → covariates → own position → leader ties, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_20_N-C-L-O.png`: Elastic net: Brier after each step of the order neighborhood → covariates → leader ties → own position, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_21_N-O-C-L.png`: Elastic net: Brier after each step of the order neighborhood → own position → covariates → leader ties, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_22_N-O-L-C.png`: Elastic net: Brier after each step of the order neighborhood → own position → leader ties → covariates, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_23_N-L-C-O.png`: Elastic net: Brier after each step of the order neighborhood → leader ties → covariates → own position, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_24_N-L-O-C.png`: Elastic net: Brier after each step of the order neighborhood → leader ties → own position → covariates, pooled and fold by fold, main sample (3,800 surveyed non-leaders).

## by_model/lasso_cv_min

The same kinds of figures for one model only. Guide: `HOW_TO_READ.md`.

**Figures**
- `brier_by_set_main.png`: Lasso (CV): pooled Brier for all 15 feature sets, with base-rate and village-oracle lines, main sample (3,800 surveyed non-leaders).
- `block_shares_main.png`: Lasso (CV): each block's order-averaged added value, with each fold as a dot, main sample (3,800 surveyed non-leaders).
- `value_by_position_main.png`: Lasso (CV): added value of each block when added 1st to 4th, main sample (3,800 surveyed non-leaders).
- `lattice_main.png`: Lasso (CV): the gain from adding each block to every set that lacks it, main sample (3,800 surveyed non-leaders).
- `calibration_main.png`: Lasso (CV): calibration by decile of the prediction, C and full set, main sample (3,800 surveyed non-leaders).
- `prediction_distributions_main.png`: Lasso (CV): histograms of predictions by actual take-up, full set, main sample (3,800 surveyed non-leaders).
- `strip_main.png`: Lasso (CV): each household's prediction, split by actual take-up, main sample (3,800 surveyed non-leaders).
- `lift_main.png`: Lasso (CV): take-up among the top 10/20/30% of predictions, C (light) and full set (dark), main sample (3,800 surveyed non-leaders).
- `by_village_main.png`: Lasso (CV): village-level calibration and gain over the base rate in each village, main sample (3,800 surveyed non-leaders).
- `within_village_auc_main.png`: Lasso (CV): within-village AUC for each held-out village, C vs full set, main sample (3,800 surveyed non-leaders).
- `by_subgroup_main.png`: Lasso (CV): calibration by caste, religion and degree, full set, main sample (3,800 surveyed non-leaders).
- `selection_top30_main.png`: Lasso (CV): the most frequently kept features, full set, main sample (3,800 surveyed non-leaders).
- `selection_channel_measure_main.png`: Lasso (CV): which tie type and network measure are kept, main sample (3,800 surveyed non-leaders).
- `coefficients_top30_main.png`: Lasso (CV): direction and size of the largest coefficients with fold range, main sample (3,800 surveyed non-leaders).
- `permutation_main.png`: Lasso (CV): permutation importance by block and by channel, with fold ranges, main sample (3,800 surveyed non-leaders).
- `brier_by_set_all_nonleaders.png`: Lasso (CV): pooled Brier for all 15 feature sets, with base-rate and village-oracle lines, comparison sample (8,441 non-leaders).
- `block_shares_all_nonleaders.png`: Lasso (CV): each block's order-averaged added value, with each fold as a dot, comparison sample (8,441 non-leaders).
- `value_by_position_all_nonleaders.png`: Lasso (CV): added value of each block when added 1st to 4th, comparison sample (8,441 non-leaders).
- `lattice_all_nonleaders.png`: Lasso (CV): the gain from adding each block to every set that lacks it, comparison sample (8,441 non-leaders).
- `calibration_all_nonleaders.png`: Lasso (CV): calibration by decile of the prediction, C and full set, comparison sample (8,441 non-leaders).
- `prediction_distributions_all_nonleaders.png`: Lasso (CV): histograms of predictions by actual take-up, full set, comparison sample (8,441 non-leaders).
- `strip_all_nonleaders.png`: Lasso (CV): each household's prediction, split by actual take-up, comparison sample (8,441 non-leaders).
- `lift_all_nonleaders.png`: Lasso (CV): take-up among the top 10/20/30% of predictions, C (light) and full set (dark), comparison sample (8,441 non-leaders).
- `by_village_all_nonleaders.png`: Lasso (CV): village-level calibration and gain over the base rate in each village, comparison sample (8,441 non-leaders).
- `within_village_auc_all_nonleaders.png`: Lasso (CV): within-village AUC for each held-out village, C vs full set, comparison sample (8,441 non-leaders).
- `by_subgroup_all_nonleaders.png`: Lasso (CV): calibration by caste, religion and degree, full set, comparison sample (8,441 non-leaders).
- `selection_top30_all_nonleaders.png`: Lasso (CV): the most frequently kept features, full set, comparison sample (8,441 non-leaders).
- `selection_channel_measure_all_nonleaders.png`: Lasso (CV): which tie type and network measure are kept, comparison sample (8,441 non-leaders).
- `coefficients_top30_all_nonleaders.png`: Lasso (CV): direction and size of the largest coefficients with fold range, comparison sample (8,441 non-leaders).
- `permutation_all_nonleaders.png`: Lasso (CV): permutation importance by block and by channel, with fold ranges, comparison sample (8,441 non-leaders).

**Tables**
- `scores_by_set_main.csv / .md`: Lasso (CV): pooled Brier, gain over the base rate (0.1538) and fold range for every feature set, main sample (3,800 surveyed non-leaders).
- `lift_main.csv / .md`: Lasso (CV): take-up among the highest-predicted households (ties counted fractionally), main sample (3,800 surveyed non-leaders).
- `by_village_main.csv / .md`: Lasso (CV), full set: each held-out village's size, actual and mean predicted take-up, gain over the base rate, and within-village AUC, main sample (3,800 surveyed non-leaders).
- `scores_by_set_all_nonleaders.csv / .md`: Lasso (CV): pooled Brier, gain over the base rate (0.1444) and fold range for every feature set, comparison sample (8,441 non-leaders).
- `lift_all_nonleaders.csv / .md`: Lasso (CV): take-up among the highest-predicted households (ties counted fractionally), comparison sample (8,441 non-leaders).
- `by_village_all_nonleaders.csv / .md`: Lasso (CV), full set: each held-out village's size, actual and mean predicted take-up, gain over the base rate, and within-village AUC, comparison sample (8,441 non-leaders).
- `tuning.csv / .md`: Lasso (CV): setting chosen in each of the 5 outer folds (fold 0-4), per sample and feature set.

## by_model/lasso_cv_min/orders_all_nonleaders

The same kinds of figures for one model only. Guide: `HOW_TO_READ.md`.

**Figures**
- `order_01_C-O-L-N.png`: Lasso (CV): Brier after each step of the order covariates → own position → leader ties → neighborhood, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_02_C-O-N-L.png`: Lasso (CV): Brier after each step of the order covariates → own position → neighborhood → leader ties, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_03_C-L-O-N.png`: Lasso (CV): Brier after each step of the order covariates → leader ties → own position → neighborhood, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_04_C-L-N-O.png`: Lasso (CV): Brier after each step of the order covariates → leader ties → neighborhood → own position, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_05_C-N-O-L.png`: Lasso (CV): Brier after each step of the order covariates → neighborhood → own position → leader ties, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_06_C-N-L-O.png`: Lasso (CV): Brier after each step of the order covariates → neighborhood → leader ties → own position, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_07_O-C-L-N.png`: Lasso (CV): Brier after each step of the order own position → covariates → leader ties → neighborhood, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_08_O-C-N-L.png`: Lasso (CV): Brier after each step of the order own position → covariates → neighborhood → leader ties, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_09_O-L-C-N.png`: Lasso (CV): Brier after each step of the order own position → leader ties → covariates → neighborhood, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_10_O-L-N-C.png`: Lasso (CV): Brier after each step of the order own position → leader ties → neighborhood → covariates, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_11_O-N-C-L.png`: Lasso (CV): Brier after each step of the order own position → neighborhood → covariates → leader ties, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_12_O-N-L-C.png`: Lasso (CV): Brier after each step of the order own position → neighborhood → leader ties → covariates, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_13_L-C-O-N.png`: Lasso (CV): Brier after each step of the order leader ties → covariates → own position → neighborhood, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_14_L-C-N-O.png`: Lasso (CV): Brier after each step of the order leader ties → covariates → neighborhood → own position, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_15_L-O-C-N.png`: Lasso (CV): Brier after each step of the order leader ties → own position → covariates → neighborhood, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_16_L-O-N-C.png`: Lasso (CV): Brier after each step of the order leader ties → own position → neighborhood → covariates, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_17_L-N-C-O.png`: Lasso (CV): Brier after each step of the order leader ties → neighborhood → covariates → own position, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_18_L-N-O-C.png`: Lasso (CV): Brier after each step of the order leader ties → neighborhood → own position → covariates, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_19_N-C-O-L.png`: Lasso (CV): Brier after each step of the order neighborhood → covariates → own position → leader ties, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_20_N-C-L-O.png`: Lasso (CV): Brier after each step of the order neighborhood → covariates → leader ties → own position, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_21_N-O-C-L.png`: Lasso (CV): Brier after each step of the order neighborhood → own position → covariates → leader ties, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_22_N-O-L-C.png`: Lasso (CV): Brier after each step of the order neighborhood → own position → leader ties → covariates, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_23_N-L-C-O.png`: Lasso (CV): Brier after each step of the order neighborhood → leader ties → covariates → own position, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_24_N-L-O-C.png`: Lasso (CV): Brier after each step of the order neighborhood → leader ties → own position → covariates, pooled and fold by fold, comparison sample (8,441 non-leaders).

## by_model/lasso_cv_min/orders_main

The same kinds of figures for one model only. Guide: `HOW_TO_READ.md`.

**Figures**
- `order_01_C-O-L-N.png`: Lasso (CV): Brier after each step of the order covariates → own position → leader ties → neighborhood, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_02_C-O-N-L.png`: Lasso (CV): Brier after each step of the order covariates → own position → neighborhood → leader ties, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_03_C-L-O-N.png`: Lasso (CV): Brier after each step of the order covariates → leader ties → own position → neighborhood, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_04_C-L-N-O.png`: Lasso (CV): Brier after each step of the order covariates → leader ties → neighborhood → own position, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_05_C-N-O-L.png`: Lasso (CV): Brier after each step of the order covariates → neighborhood → own position → leader ties, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_06_C-N-L-O.png`: Lasso (CV): Brier after each step of the order covariates → neighborhood → leader ties → own position, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_07_O-C-L-N.png`: Lasso (CV): Brier after each step of the order own position → covariates → leader ties → neighborhood, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_08_O-C-N-L.png`: Lasso (CV): Brier after each step of the order own position → covariates → neighborhood → leader ties, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_09_O-L-C-N.png`: Lasso (CV): Brier after each step of the order own position → leader ties → covariates → neighborhood, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_10_O-L-N-C.png`: Lasso (CV): Brier after each step of the order own position → leader ties → neighborhood → covariates, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_11_O-N-C-L.png`: Lasso (CV): Brier after each step of the order own position → neighborhood → covariates → leader ties, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_12_O-N-L-C.png`: Lasso (CV): Brier after each step of the order own position → neighborhood → leader ties → covariates, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_13_L-C-O-N.png`: Lasso (CV): Brier after each step of the order leader ties → covariates → own position → neighborhood, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_14_L-C-N-O.png`: Lasso (CV): Brier after each step of the order leader ties → covariates → neighborhood → own position, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_15_L-O-C-N.png`: Lasso (CV): Brier after each step of the order leader ties → own position → covariates → neighborhood, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_16_L-O-N-C.png`: Lasso (CV): Brier after each step of the order leader ties → own position → neighborhood → covariates, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_17_L-N-C-O.png`: Lasso (CV): Brier after each step of the order leader ties → neighborhood → covariates → own position, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_18_L-N-O-C.png`: Lasso (CV): Brier after each step of the order leader ties → neighborhood → own position → covariates, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_19_N-C-O-L.png`: Lasso (CV): Brier after each step of the order neighborhood → covariates → own position → leader ties, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_20_N-C-L-O.png`: Lasso (CV): Brier after each step of the order neighborhood → covariates → leader ties → own position, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_21_N-O-C-L.png`: Lasso (CV): Brier after each step of the order neighborhood → own position → covariates → leader ties, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_22_N-O-L-C.png`: Lasso (CV): Brier after each step of the order neighborhood → own position → leader ties → covariates, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_23_N-L-C-O.png`: Lasso (CV): Brier after each step of the order neighborhood → leader ties → covariates → own position, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_24_N-L-O-C.png`: Lasso (CV): Brier after each step of the order neighborhood → leader ties → own position → covariates, pooled and fold by fold, main sample (3,800 surveyed non-leaders).

## by_model/plugin_post

The same kinds of figures for one model only. Guide: `HOW_TO_READ.md`.

**Figures**
- `brier_by_set_main.png`: Plug-in post-lasso: pooled Brier for all 15 feature sets, with base-rate and village-oracle lines, main sample (3,800 surveyed non-leaders).
- `block_shares_main.png`: Plug-in post-lasso: each block's order-averaged added value, with each fold as a dot, main sample (3,800 surveyed non-leaders).
- `value_by_position_main.png`: Plug-in post-lasso: added value of each block when added 1st to 4th, main sample (3,800 surveyed non-leaders).
- `lattice_main.png`: Plug-in post-lasso: the gain from adding each block to every set that lacks it, main sample (3,800 surveyed non-leaders).
- `calibration_main.png`: Plug-in post-lasso: calibration by decile of the prediction, C and full set, main sample (3,800 surveyed non-leaders).
- `prediction_distributions_main.png`: Plug-in post-lasso: histograms of predictions by actual take-up, full set, main sample (3,800 surveyed non-leaders).
- `strip_main.png`: Plug-in post-lasso: each household's prediction, split by actual take-up, main sample (3,800 surveyed non-leaders).
- `lift_main.png`: Plug-in post-lasso: take-up among the top 10/20/30% of predictions, C (light) and full set (dark), main sample (3,800 surveyed non-leaders).
- `by_village_main.png`: Plug-in post-lasso: village-level calibration and gain over the base rate in each village, main sample (3,800 surveyed non-leaders).
- `within_village_auc_main.png`: Plug-in post-lasso: within-village AUC for each held-out village, C vs full set, main sample (3,800 surveyed non-leaders).
- `by_subgroup_main.png`: Plug-in post-lasso: calibration by caste, religion and degree, full set, main sample (3,800 surveyed non-leaders).
- `selection_top30_main.png`: Plug-in post-lasso: the most frequently kept features, full set, main sample (3,800 surveyed non-leaders).
- `selection_channel_measure_main.png`: Plug-in post-lasso: which tie type and network measure are kept, main sample (3,800 surveyed non-leaders).
- `brier_by_set_all_nonleaders.png`: Plug-in post-lasso: pooled Brier for all 15 feature sets, with base-rate and village-oracle lines, comparison sample (8,441 non-leaders).
- `block_shares_all_nonleaders.png`: Plug-in post-lasso: each block's order-averaged added value, with each fold as a dot, comparison sample (8,441 non-leaders).
- `value_by_position_all_nonleaders.png`: Plug-in post-lasso: added value of each block when added 1st to 4th, comparison sample (8,441 non-leaders).
- `lattice_all_nonleaders.png`: Plug-in post-lasso: the gain from adding each block to every set that lacks it, comparison sample (8,441 non-leaders).
- `calibration_all_nonleaders.png`: Plug-in post-lasso: calibration by decile of the prediction, C and full set, comparison sample (8,441 non-leaders).
- `prediction_distributions_all_nonleaders.png`: Plug-in post-lasso: histograms of predictions by actual take-up, full set, comparison sample (8,441 non-leaders).
- `strip_all_nonleaders.png`: Plug-in post-lasso: each household's prediction, split by actual take-up, comparison sample (8,441 non-leaders).
- `lift_all_nonleaders.png`: Plug-in post-lasso: take-up among the top 10/20/30% of predictions, C (light) and full set (dark), comparison sample (8,441 non-leaders).
- `by_village_all_nonleaders.png`: Plug-in post-lasso: village-level calibration and gain over the base rate in each village, comparison sample (8,441 non-leaders).
- `within_village_auc_all_nonleaders.png`: Plug-in post-lasso: within-village AUC for each held-out village, C vs full set, comparison sample (8,441 non-leaders).
- `by_subgroup_all_nonleaders.png`: Plug-in post-lasso: calibration by caste, religion and degree, full set, comparison sample (8,441 non-leaders).
- `selection_top30_all_nonleaders.png`: Plug-in post-lasso: the most frequently kept features, full set, comparison sample (8,441 non-leaders).
- `selection_channel_measure_all_nonleaders.png`: Plug-in post-lasso: which tie type and network measure are kept, comparison sample (8,441 non-leaders).

**Tables**
- `scores_by_set_main.csv / .md`: Plug-in post-lasso: pooled Brier, gain over the base rate (0.1538) and fold range for every feature set, main sample (3,800 surveyed non-leaders).
- `lift_main.csv / .md`: Plug-in post-lasso: take-up among the highest-predicted households (ties counted fractionally), main sample (3,800 surveyed non-leaders).
- `by_village_main.csv / .md`: Plug-in post-lasso, full set: each held-out village's size, actual and mean predicted take-up, gain over the base rate, and within-village AUC, main sample (3,800 surveyed non-leaders).
- `scores_by_set_all_nonleaders.csv / .md`: Plug-in post-lasso: pooled Brier, gain over the base rate (0.1444) and fold range for every feature set, comparison sample (8,441 non-leaders).
- `lift_all_nonleaders.csv / .md`: Plug-in post-lasso: take-up among the highest-predicted households (ties counted fractionally), comparison sample (8,441 non-leaders).
- `by_village_all_nonleaders.csv / .md`: Plug-in post-lasso, full set: each held-out village's size, actual and mean predicted take-up, gain over the base rate, and within-village AUC, comparison sample (8,441 non-leaders).
- `tuning.csv / .md`: Plug-in post-lasso: setting chosen in each of the 5 outer folds (fold 0-4), per sample and feature set.

## by_model/plugin_post/orders_all_nonleaders

The same kinds of figures for one model only. Guide: `HOW_TO_READ.md`.

**Figures**
- `order_01_C-O-L-N.png`: Plug-in post-lasso: Brier after each step of the order covariates → own position → leader ties → neighborhood, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_02_C-O-N-L.png`: Plug-in post-lasso: Brier after each step of the order covariates → own position → neighborhood → leader ties, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_03_C-L-O-N.png`: Plug-in post-lasso: Brier after each step of the order covariates → leader ties → own position → neighborhood, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_04_C-L-N-O.png`: Plug-in post-lasso: Brier after each step of the order covariates → leader ties → neighborhood → own position, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_05_C-N-O-L.png`: Plug-in post-lasso: Brier after each step of the order covariates → neighborhood → own position → leader ties, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_06_C-N-L-O.png`: Plug-in post-lasso: Brier after each step of the order covariates → neighborhood → leader ties → own position, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_07_O-C-L-N.png`: Plug-in post-lasso: Brier after each step of the order own position → covariates → leader ties → neighborhood, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_08_O-C-N-L.png`: Plug-in post-lasso: Brier after each step of the order own position → covariates → neighborhood → leader ties, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_09_O-L-C-N.png`: Plug-in post-lasso: Brier after each step of the order own position → leader ties → covariates → neighborhood, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_10_O-L-N-C.png`: Plug-in post-lasso: Brier after each step of the order own position → leader ties → neighborhood → covariates, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_11_O-N-C-L.png`: Plug-in post-lasso: Brier after each step of the order own position → neighborhood → covariates → leader ties, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_12_O-N-L-C.png`: Plug-in post-lasso: Brier after each step of the order own position → neighborhood → leader ties → covariates, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_13_L-C-O-N.png`: Plug-in post-lasso: Brier after each step of the order leader ties → covariates → own position → neighborhood, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_14_L-C-N-O.png`: Plug-in post-lasso: Brier after each step of the order leader ties → covariates → neighborhood → own position, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_15_L-O-C-N.png`: Plug-in post-lasso: Brier after each step of the order leader ties → own position → covariates → neighborhood, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_16_L-O-N-C.png`: Plug-in post-lasso: Brier after each step of the order leader ties → own position → neighborhood → covariates, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_17_L-N-C-O.png`: Plug-in post-lasso: Brier after each step of the order leader ties → neighborhood → covariates → own position, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_18_L-N-O-C.png`: Plug-in post-lasso: Brier after each step of the order leader ties → neighborhood → own position → covariates, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_19_N-C-O-L.png`: Plug-in post-lasso: Brier after each step of the order neighborhood → covariates → own position → leader ties, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_20_N-C-L-O.png`: Plug-in post-lasso: Brier after each step of the order neighborhood → covariates → leader ties → own position, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_21_N-O-C-L.png`: Plug-in post-lasso: Brier after each step of the order neighborhood → own position → covariates → leader ties, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_22_N-O-L-C.png`: Plug-in post-lasso: Brier after each step of the order neighborhood → own position → leader ties → covariates, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_23_N-L-C-O.png`: Plug-in post-lasso: Brier after each step of the order neighborhood → leader ties → covariates → own position, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_24_N-L-O-C.png`: Plug-in post-lasso: Brier after each step of the order neighborhood → leader ties → own position → covariates, pooled and fold by fold, comparison sample (8,441 non-leaders).

## by_model/plugin_post/orders_main

The same kinds of figures for one model only. Guide: `HOW_TO_READ.md`.

**Figures**
- `order_01_C-O-L-N.png`: Plug-in post-lasso: Brier after each step of the order covariates → own position → leader ties → neighborhood, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_02_C-O-N-L.png`: Plug-in post-lasso: Brier after each step of the order covariates → own position → neighborhood → leader ties, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_03_C-L-O-N.png`: Plug-in post-lasso: Brier after each step of the order covariates → leader ties → own position → neighborhood, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_04_C-L-N-O.png`: Plug-in post-lasso: Brier after each step of the order covariates → leader ties → neighborhood → own position, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_05_C-N-O-L.png`: Plug-in post-lasso: Brier after each step of the order covariates → neighborhood → own position → leader ties, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_06_C-N-L-O.png`: Plug-in post-lasso: Brier after each step of the order covariates → neighborhood → leader ties → own position, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_07_O-C-L-N.png`: Plug-in post-lasso: Brier after each step of the order own position → covariates → leader ties → neighborhood, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_08_O-C-N-L.png`: Plug-in post-lasso: Brier after each step of the order own position → covariates → neighborhood → leader ties, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_09_O-L-C-N.png`: Plug-in post-lasso: Brier after each step of the order own position → leader ties → covariates → neighborhood, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_10_O-L-N-C.png`: Plug-in post-lasso: Brier after each step of the order own position → leader ties → neighborhood → covariates, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_11_O-N-C-L.png`: Plug-in post-lasso: Brier after each step of the order own position → neighborhood → covariates → leader ties, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_12_O-N-L-C.png`: Plug-in post-lasso: Brier after each step of the order own position → neighborhood → leader ties → covariates, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_13_L-C-O-N.png`: Plug-in post-lasso: Brier after each step of the order leader ties → covariates → own position → neighborhood, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_14_L-C-N-O.png`: Plug-in post-lasso: Brier after each step of the order leader ties → covariates → neighborhood → own position, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_15_L-O-C-N.png`: Plug-in post-lasso: Brier after each step of the order leader ties → own position → covariates → neighborhood, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_16_L-O-N-C.png`: Plug-in post-lasso: Brier after each step of the order leader ties → own position → neighborhood → covariates, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_17_L-N-C-O.png`: Plug-in post-lasso: Brier after each step of the order leader ties → neighborhood → covariates → own position, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_18_L-N-O-C.png`: Plug-in post-lasso: Brier after each step of the order leader ties → neighborhood → own position → covariates, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_19_N-C-O-L.png`: Plug-in post-lasso: Brier after each step of the order neighborhood → covariates → own position → leader ties, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_20_N-C-L-O.png`: Plug-in post-lasso: Brier after each step of the order neighborhood → covariates → leader ties → own position, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_21_N-O-C-L.png`: Plug-in post-lasso: Brier after each step of the order neighborhood → own position → covariates → leader ties, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_22_N-O-L-C.png`: Plug-in post-lasso: Brier after each step of the order neighborhood → own position → leader ties → covariates, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_23_N-L-C-O.png`: Plug-in post-lasso: Brier after each step of the order neighborhood → leader ties → covariates → own position, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_24_N-L-O-C.png`: Plug-in post-lasso: Brier after each step of the order neighborhood → leader ties → own position → covariates, pooled and fold by fold, main sample (3,800 surveyed non-leaders).

## by_model/random_forest

The same kinds of figures for one model only. Guide: `HOW_TO_READ.md`.

**Figures**
- `brier_by_set_main.png`: Random forest: pooled Brier for all 15 feature sets, with base-rate and village-oracle lines, main sample (3,800 surveyed non-leaders).
- `block_shares_main.png`: Random forest: each block's order-averaged added value, with each fold as a dot, main sample (3,800 surveyed non-leaders).
- `value_by_position_main.png`: Random forest: added value of each block when added 1st to 4th, main sample (3,800 surveyed non-leaders).
- `lattice_main.png`: Random forest: the gain from adding each block to every set that lacks it, main sample (3,800 surveyed non-leaders).
- `calibration_main.png`: Random forest: calibration by decile of the prediction, C and full set, main sample (3,800 surveyed non-leaders).
- `prediction_distributions_main.png`: Random forest: histograms of predictions by actual take-up, full set, main sample (3,800 surveyed non-leaders).
- `strip_main.png`: Random forest: each household's prediction, split by actual take-up, main sample (3,800 surveyed non-leaders).
- `lift_main.png`: Random forest: take-up among the top 10/20/30% of predictions, C (light) and full set (dark), main sample (3,800 surveyed non-leaders).
- `by_village_main.png`: Random forest: village-level calibration and gain over the base rate in each village, main sample (3,800 surveyed non-leaders).
- `within_village_auc_main.png`: Random forest: within-village AUC for each held-out village, C vs full set, main sample (3,800 surveyed non-leaders).
- `by_subgroup_main.png`: Random forest: calibration by caste, religion and degree, full set, main sample (3,800 surveyed non-leaders).
- `permutation_main.png`: Random forest: permutation importance by block and by channel, with fold ranges, main sample (3,800 surveyed non-leaders).
- `brier_by_set_all_nonleaders.png`: Random forest: pooled Brier for all 15 feature sets, with base-rate and village-oracle lines, comparison sample (8,441 non-leaders).
- `block_shares_all_nonleaders.png`: Random forest: each block's order-averaged added value, with each fold as a dot, comparison sample (8,441 non-leaders).
- `value_by_position_all_nonleaders.png`: Random forest: added value of each block when added 1st to 4th, comparison sample (8,441 non-leaders).
- `lattice_all_nonleaders.png`: Random forest: the gain from adding each block to every set that lacks it, comparison sample (8,441 non-leaders).
- `calibration_all_nonleaders.png`: Random forest: calibration by decile of the prediction, C and full set, comparison sample (8,441 non-leaders).
- `prediction_distributions_all_nonleaders.png`: Random forest: histograms of predictions by actual take-up, full set, comparison sample (8,441 non-leaders).
- `strip_all_nonleaders.png`: Random forest: each household's prediction, split by actual take-up, comparison sample (8,441 non-leaders).
- `lift_all_nonleaders.png`: Random forest: take-up among the top 10/20/30% of predictions, C (light) and full set (dark), comparison sample (8,441 non-leaders).
- `by_village_all_nonleaders.png`: Random forest: village-level calibration and gain over the base rate in each village, comparison sample (8,441 non-leaders).
- `within_village_auc_all_nonleaders.png`: Random forest: within-village AUC for each held-out village, C vs full set, comparison sample (8,441 non-leaders).
- `by_subgroup_all_nonleaders.png`: Random forest: calibration by caste, religion and degree, full set, comparison sample (8,441 non-leaders).
- `permutation_all_nonleaders.png`: Random forest: permutation importance by block and by channel, with fold ranges, comparison sample (8,441 non-leaders).
- `partial_dependence_main.png`: Random forest: shape of the fitted relationship for the top features, main sample (3,800 surveyed non-leaders).
- `partial_dependence_all_nonleaders.png`: Random forest: shape of the fitted relationship for the top features, comparison sample (8,441 non-leaders).

**Tables**
- `scores_by_set_main.csv / .md`: Random forest: pooled Brier, gain over the base rate (0.1538) and fold range for every feature set, main sample (3,800 surveyed non-leaders).
- `lift_main.csv / .md`: Random forest: take-up among the highest-predicted households (ties counted fractionally), main sample (3,800 surveyed non-leaders).
- `by_village_main.csv / .md`: Random forest, full set: each held-out village's size, actual and mean predicted take-up, gain over the base rate, and within-village AUC, main sample (3,800 surveyed non-leaders).
- `scores_by_set_all_nonleaders.csv / .md`: Random forest: pooled Brier, gain over the base rate (0.1444) and fold range for every feature set, comparison sample (8,441 non-leaders).
- `lift_all_nonleaders.csv / .md`: Random forest: take-up among the highest-predicted households (ties counted fractionally), comparison sample (8,441 non-leaders).
- `by_village_all_nonleaders.csv / .md`: Random forest, full set: each held-out village's size, actual and mean predicted take-up, gain over the base rate, and within-village AUC, comparison sample (8,441 non-leaders).
- `tuning.csv / .md`: Random forest: setting chosen in each of the 5 outer folds (fold 0-4), per sample and feature set.

## by_model/random_forest/orders_all_nonleaders

The same kinds of figures for one model only. Guide: `HOW_TO_READ.md`.

**Figures**
- `order_01_C-O-L-N.png`: Random forest: Brier after each step of the order covariates → own position → leader ties → neighborhood, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_02_C-O-N-L.png`: Random forest: Brier after each step of the order covariates → own position → neighborhood → leader ties, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_03_C-L-O-N.png`: Random forest: Brier after each step of the order covariates → leader ties → own position → neighborhood, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_04_C-L-N-O.png`: Random forest: Brier after each step of the order covariates → leader ties → neighborhood → own position, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_05_C-N-O-L.png`: Random forest: Brier after each step of the order covariates → neighborhood → own position → leader ties, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_06_C-N-L-O.png`: Random forest: Brier after each step of the order covariates → neighborhood → leader ties → own position, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_07_O-C-L-N.png`: Random forest: Brier after each step of the order own position → covariates → leader ties → neighborhood, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_08_O-C-N-L.png`: Random forest: Brier after each step of the order own position → covariates → neighborhood → leader ties, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_09_O-L-C-N.png`: Random forest: Brier after each step of the order own position → leader ties → covariates → neighborhood, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_10_O-L-N-C.png`: Random forest: Brier after each step of the order own position → leader ties → neighborhood → covariates, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_11_O-N-C-L.png`: Random forest: Brier after each step of the order own position → neighborhood → covariates → leader ties, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_12_O-N-L-C.png`: Random forest: Brier after each step of the order own position → neighborhood → leader ties → covariates, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_13_L-C-O-N.png`: Random forest: Brier after each step of the order leader ties → covariates → own position → neighborhood, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_14_L-C-N-O.png`: Random forest: Brier after each step of the order leader ties → covariates → neighborhood → own position, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_15_L-O-C-N.png`: Random forest: Brier after each step of the order leader ties → own position → covariates → neighborhood, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_16_L-O-N-C.png`: Random forest: Brier after each step of the order leader ties → own position → neighborhood → covariates, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_17_L-N-C-O.png`: Random forest: Brier after each step of the order leader ties → neighborhood → covariates → own position, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_18_L-N-O-C.png`: Random forest: Brier after each step of the order leader ties → neighborhood → own position → covariates, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_19_N-C-O-L.png`: Random forest: Brier after each step of the order neighborhood → covariates → own position → leader ties, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_20_N-C-L-O.png`: Random forest: Brier after each step of the order neighborhood → covariates → leader ties → own position, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_21_N-O-C-L.png`: Random forest: Brier after each step of the order neighborhood → own position → covariates → leader ties, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_22_N-O-L-C.png`: Random forest: Brier after each step of the order neighborhood → own position → leader ties → covariates, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_23_N-L-C-O.png`: Random forest: Brier after each step of the order neighborhood → leader ties → covariates → own position, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_24_N-L-O-C.png`: Random forest: Brier after each step of the order neighborhood → leader ties → own position → covariates, pooled and fold by fold, comparison sample (8,441 non-leaders).

## by_model/random_forest/orders_main

The same kinds of figures for one model only. Guide: `HOW_TO_READ.md`.

**Figures**
- `order_01_C-O-L-N.png`: Random forest: Brier after each step of the order covariates → own position → leader ties → neighborhood, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_02_C-O-N-L.png`: Random forest: Brier after each step of the order covariates → own position → neighborhood → leader ties, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_03_C-L-O-N.png`: Random forest: Brier after each step of the order covariates → leader ties → own position → neighborhood, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_04_C-L-N-O.png`: Random forest: Brier after each step of the order covariates → leader ties → neighborhood → own position, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_05_C-N-O-L.png`: Random forest: Brier after each step of the order covariates → neighborhood → own position → leader ties, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_06_C-N-L-O.png`: Random forest: Brier after each step of the order covariates → neighborhood → leader ties → own position, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_07_O-C-L-N.png`: Random forest: Brier after each step of the order own position → covariates → leader ties → neighborhood, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_08_O-C-N-L.png`: Random forest: Brier after each step of the order own position → covariates → neighborhood → leader ties, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_09_O-L-C-N.png`: Random forest: Brier after each step of the order own position → leader ties → covariates → neighborhood, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_10_O-L-N-C.png`: Random forest: Brier after each step of the order own position → leader ties → neighborhood → covariates, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_11_O-N-C-L.png`: Random forest: Brier after each step of the order own position → neighborhood → covariates → leader ties, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_12_O-N-L-C.png`: Random forest: Brier after each step of the order own position → neighborhood → leader ties → covariates, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_13_L-C-O-N.png`: Random forest: Brier after each step of the order leader ties → covariates → own position → neighborhood, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_14_L-C-N-O.png`: Random forest: Brier after each step of the order leader ties → covariates → neighborhood → own position, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_15_L-O-C-N.png`: Random forest: Brier after each step of the order leader ties → own position → covariates → neighborhood, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_16_L-O-N-C.png`: Random forest: Brier after each step of the order leader ties → own position → neighborhood → covariates, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_17_L-N-C-O.png`: Random forest: Brier after each step of the order leader ties → neighborhood → covariates → own position, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_18_L-N-O-C.png`: Random forest: Brier after each step of the order leader ties → neighborhood → own position → covariates, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_19_N-C-O-L.png`: Random forest: Brier after each step of the order neighborhood → covariates → own position → leader ties, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_20_N-C-L-O.png`: Random forest: Brier after each step of the order neighborhood → covariates → leader ties → own position, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_21_N-O-C-L.png`: Random forest: Brier after each step of the order neighborhood → own position → covariates → leader ties, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_22_N-O-L-C.png`: Random forest: Brier after each step of the order neighborhood → own position → leader ties → covariates, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_23_N-L-C-O.png`: Random forest: Brier after each step of the order neighborhood → leader ties → covariates → own position, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_24_N-L-O-C.png`: Random forest: Brier after each step of the order neighborhood → leader ties → own position → covariates, pooled and fold by fold, main sample (3,800 surveyed non-leaders).

## by_model/relaxed_lasso

The same kinds of figures for one model only. Guide: `HOW_TO_READ.md`.

**Figures**
- `brier_by_set_main.png`: Relaxed lasso: pooled Brier for all 15 feature sets, with base-rate and village-oracle lines, main sample (3,800 surveyed non-leaders).
- `block_shares_main.png`: Relaxed lasso: each block's order-averaged added value, with each fold as a dot, main sample (3,800 surveyed non-leaders).
- `value_by_position_main.png`: Relaxed lasso: added value of each block when added 1st to 4th, main sample (3,800 surveyed non-leaders).
- `lattice_main.png`: Relaxed lasso: the gain from adding each block to every set that lacks it, main sample (3,800 surveyed non-leaders).
- `calibration_main.png`: Relaxed lasso: calibration by decile of the prediction, C and full set, main sample (3,800 surveyed non-leaders).
- `prediction_distributions_main.png`: Relaxed lasso: histograms of predictions by actual take-up, full set, main sample (3,800 surveyed non-leaders).
- `strip_main.png`: Relaxed lasso: each household's prediction, split by actual take-up, main sample (3,800 surveyed non-leaders).
- `lift_main.png`: Relaxed lasso: take-up among the top 10/20/30% of predictions, C (light) and full set (dark), main sample (3,800 surveyed non-leaders).
- `by_village_main.png`: Relaxed lasso: village-level calibration and gain over the base rate in each village, main sample (3,800 surveyed non-leaders).
- `within_village_auc_main.png`: Relaxed lasso: within-village AUC for each held-out village, C vs full set, main sample (3,800 surveyed non-leaders).
- `by_subgroup_main.png`: Relaxed lasso: calibration by caste, religion and degree, full set, main sample (3,800 surveyed non-leaders).
- `selection_top30_main.png`: Relaxed lasso: the most frequently kept features, full set, main sample (3,800 surveyed non-leaders).
- `selection_channel_measure_main.png`: Relaxed lasso: which tie type and network measure are kept, main sample (3,800 surveyed non-leaders).
- `coefficients_top30_main.png`: Relaxed lasso: direction and size of the largest coefficients with fold range, main sample (3,800 surveyed non-leaders).
- `brier_by_set_all_nonleaders.png`: Relaxed lasso: pooled Brier for all 15 feature sets, with base-rate and village-oracle lines, comparison sample (8,441 non-leaders).
- `block_shares_all_nonleaders.png`: Relaxed lasso: each block's order-averaged added value, with each fold as a dot, comparison sample (8,441 non-leaders).
- `value_by_position_all_nonleaders.png`: Relaxed lasso: added value of each block when added 1st to 4th, comparison sample (8,441 non-leaders).
- `lattice_all_nonleaders.png`: Relaxed lasso: the gain from adding each block to every set that lacks it, comparison sample (8,441 non-leaders).
- `calibration_all_nonleaders.png`: Relaxed lasso: calibration by decile of the prediction, C and full set, comparison sample (8,441 non-leaders).
- `prediction_distributions_all_nonleaders.png`: Relaxed lasso: histograms of predictions by actual take-up, full set, comparison sample (8,441 non-leaders).
- `strip_all_nonleaders.png`: Relaxed lasso: each household's prediction, split by actual take-up, comparison sample (8,441 non-leaders).
- `lift_all_nonleaders.png`: Relaxed lasso: take-up among the top 10/20/30% of predictions, C (light) and full set (dark), comparison sample (8,441 non-leaders).
- `by_village_all_nonleaders.png`: Relaxed lasso: village-level calibration and gain over the base rate in each village, comparison sample (8,441 non-leaders).
- `within_village_auc_all_nonleaders.png`: Relaxed lasso: within-village AUC for each held-out village, C vs full set, comparison sample (8,441 non-leaders).
- `by_subgroup_all_nonleaders.png`: Relaxed lasso: calibration by caste, religion and degree, full set, comparison sample (8,441 non-leaders).
- `selection_top30_all_nonleaders.png`: Relaxed lasso: the most frequently kept features, full set, comparison sample (8,441 non-leaders).
- `selection_channel_measure_all_nonleaders.png`: Relaxed lasso: which tie type and network measure are kept, comparison sample (8,441 non-leaders).
- `coefficients_top30_all_nonleaders.png`: Relaxed lasso: direction and size of the largest coefficients with fold range, comparison sample (8,441 non-leaders).

**Tables**
- `scores_by_set_main.csv / .md`: Relaxed lasso: pooled Brier, gain over the base rate (0.1538) and fold range for every feature set, main sample (3,800 surveyed non-leaders).
- `lift_main.csv / .md`: Relaxed lasso: take-up among the highest-predicted households (ties counted fractionally), main sample (3,800 surveyed non-leaders).
- `by_village_main.csv / .md`: Relaxed lasso, full set: each held-out village's size, actual and mean predicted take-up, gain over the base rate, and within-village AUC, main sample (3,800 surveyed non-leaders).
- `scores_by_set_all_nonleaders.csv / .md`: Relaxed lasso: pooled Brier, gain over the base rate (0.1444) and fold range for every feature set, comparison sample (8,441 non-leaders).
- `lift_all_nonleaders.csv / .md`: Relaxed lasso: take-up among the highest-predicted households (ties counted fractionally), comparison sample (8,441 non-leaders).
- `by_village_all_nonleaders.csv / .md`: Relaxed lasso, full set: each held-out village's size, actual and mean predicted take-up, gain over the base rate, and within-village AUC, comparison sample (8,441 non-leaders).
- `tuning.csv / .md`: Relaxed lasso: setting chosen in each of the 5 outer folds (fold 0-4), per sample and feature set.

## by_model/relaxed_lasso/orders_all_nonleaders

The same kinds of figures for one model only. Guide: `HOW_TO_READ.md`.

**Figures**
- `order_01_C-O-L-N.png`: Relaxed lasso: Brier after each step of the order covariates → own position → leader ties → neighborhood, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_02_C-O-N-L.png`: Relaxed lasso: Brier after each step of the order covariates → own position → neighborhood → leader ties, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_03_C-L-O-N.png`: Relaxed lasso: Brier after each step of the order covariates → leader ties → own position → neighborhood, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_04_C-L-N-O.png`: Relaxed lasso: Brier after each step of the order covariates → leader ties → neighborhood → own position, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_05_C-N-O-L.png`: Relaxed lasso: Brier after each step of the order covariates → neighborhood → own position → leader ties, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_06_C-N-L-O.png`: Relaxed lasso: Brier after each step of the order covariates → neighborhood → leader ties → own position, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_07_O-C-L-N.png`: Relaxed lasso: Brier after each step of the order own position → covariates → leader ties → neighborhood, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_08_O-C-N-L.png`: Relaxed lasso: Brier after each step of the order own position → covariates → neighborhood → leader ties, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_09_O-L-C-N.png`: Relaxed lasso: Brier after each step of the order own position → leader ties → covariates → neighborhood, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_10_O-L-N-C.png`: Relaxed lasso: Brier after each step of the order own position → leader ties → neighborhood → covariates, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_11_O-N-C-L.png`: Relaxed lasso: Brier after each step of the order own position → neighborhood → covariates → leader ties, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_12_O-N-L-C.png`: Relaxed lasso: Brier after each step of the order own position → neighborhood → leader ties → covariates, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_13_L-C-O-N.png`: Relaxed lasso: Brier after each step of the order leader ties → covariates → own position → neighborhood, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_14_L-C-N-O.png`: Relaxed lasso: Brier after each step of the order leader ties → covariates → neighborhood → own position, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_15_L-O-C-N.png`: Relaxed lasso: Brier after each step of the order leader ties → own position → covariates → neighborhood, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_16_L-O-N-C.png`: Relaxed lasso: Brier after each step of the order leader ties → own position → neighborhood → covariates, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_17_L-N-C-O.png`: Relaxed lasso: Brier after each step of the order leader ties → neighborhood → covariates → own position, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_18_L-N-O-C.png`: Relaxed lasso: Brier after each step of the order leader ties → neighborhood → own position → covariates, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_19_N-C-O-L.png`: Relaxed lasso: Brier after each step of the order neighborhood → covariates → own position → leader ties, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_20_N-C-L-O.png`: Relaxed lasso: Brier after each step of the order neighborhood → covariates → leader ties → own position, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_21_N-O-C-L.png`: Relaxed lasso: Brier after each step of the order neighborhood → own position → covariates → leader ties, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_22_N-O-L-C.png`: Relaxed lasso: Brier after each step of the order neighborhood → own position → leader ties → covariates, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_23_N-L-C-O.png`: Relaxed lasso: Brier after each step of the order neighborhood → leader ties → covariates → own position, pooled and fold by fold, comparison sample (8,441 non-leaders).
- `order_24_N-L-O-C.png`: Relaxed lasso: Brier after each step of the order neighborhood → leader ties → own position → covariates, pooled and fold by fold, comparison sample (8,441 non-leaders).

## by_model/relaxed_lasso/orders_main

The same kinds of figures for one model only. Guide: `HOW_TO_READ.md`.

**Figures**
- `order_01_C-O-L-N.png`: Relaxed lasso: Brier after each step of the order covariates → own position → leader ties → neighborhood, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_02_C-O-N-L.png`: Relaxed lasso: Brier after each step of the order covariates → own position → neighborhood → leader ties, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_03_C-L-O-N.png`: Relaxed lasso: Brier after each step of the order covariates → leader ties → own position → neighborhood, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_04_C-L-N-O.png`: Relaxed lasso: Brier after each step of the order covariates → leader ties → neighborhood → own position, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_05_C-N-O-L.png`: Relaxed lasso: Brier after each step of the order covariates → neighborhood → own position → leader ties, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_06_C-N-L-O.png`: Relaxed lasso: Brier after each step of the order covariates → neighborhood → leader ties → own position, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_07_O-C-L-N.png`: Relaxed lasso: Brier after each step of the order own position → covariates → leader ties → neighborhood, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_08_O-C-N-L.png`: Relaxed lasso: Brier after each step of the order own position → covariates → neighborhood → leader ties, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_09_O-L-C-N.png`: Relaxed lasso: Brier after each step of the order own position → leader ties → covariates → neighborhood, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_10_O-L-N-C.png`: Relaxed lasso: Brier after each step of the order own position → leader ties → neighborhood → covariates, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_11_O-N-C-L.png`: Relaxed lasso: Brier after each step of the order own position → neighborhood → covariates → leader ties, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_12_O-N-L-C.png`: Relaxed lasso: Brier after each step of the order own position → neighborhood → leader ties → covariates, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_13_L-C-O-N.png`: Relaxed lasso: Brier after each step of the order leader ties → covariates → own position → neighborhood, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_14_L-C-N-O.png`: Relaxed lasso: Brier after each step of the order leader ties → covariates → neighborhood → own position, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_15_L-O-C-N.png`: Relaxed lasso: Brier after each step of the order leader ties → own position → covariates → neighborhood, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_16_L-O-N-C.png`: Relaxed lasso: Brier after each step of the order leader ties → own position → neighborhood → covariates, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_17_L-N-C-O.png`: Relaxed lasso: Brier after each step of the order leader ties → neighborhood → covariates → own position, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_18_L-N-O-C.png`: Relaxed lasso: Brier after each step of the order leader ties → neighborhood → own position → covariates, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_19_N-C-O-L.png`: Relaxed lasso: Brier after each step of the order neighborhood → covariates → own position → leader ties, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_20_N-C-L-O.png`: Relaxed lasso: Brier after each step of the order neighborhood → covariates → leader ties → own position, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_21_N-O-C-L.png`: Relaxed lasso: Brier after each step of the order neighborhood → own position → covariates → leader ties, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_22_N-O-L-C.png`: Relaxed lasso: Brier after each step of the order neighborhood → own position → leader ties → covariates, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_23_N-L-C-O.png`: Relaxed lasso: Brier after each step of the order neighborhood → leader ties → covariates → own position, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
- `order_24_N-L-O-C.png`: Relaxed lasso: Brier after each step of the order neighborhood → leader ties → own position → covariates, pooled and fold by fold, main sample (3,800 surveyed non-leaders).
