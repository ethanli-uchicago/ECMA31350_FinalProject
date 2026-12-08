# How to read the figures in `01_scores`

Conventions: Brier score is the main score (lower is better). The base rate predicts every household at the training villages' take-up rate; a model must beat it. "Gain" = base-rate Brier − model Brier, so positive = better. C = covariates, O = own network position, L = leader ties, N = neighborhood. Every score is for villages the model never saw. The village-mean oracle (dotted line on Brier axes) is not a model: it predicts each household at its own village's actual take-up, which no model could know for a new village; the gap between the base rate and the oracle is how much accuracy is available just from knowing which village a household is in.

## What the numbers say for this folder

Differences under about 0.001 in Brier (10 in the ×1e-4 units below) are within the noise from how villages fall into folds.

**main sample (3,800 surveyed non-leaders)** (base-rate Brier 0.1538; village-mean oracle 0.1453, a reference that knows each village's actual take-up):
- **Lasso (CV):** C 0.1509, full set 0.1519 (not lower than C, by 0.0011); best set C (0.1509). Block values averaged over the 24 orders (×1e-4, positive = helps): covariates +14.7, own position -3.7, leader ties -1.3, neighborhood +7.5. Against the base rate: O alone does not beat it (0.1542), L alone does not beat it (0.1538), N alone beats it (0.1515).
- **Relaxed lasso:** C 0.1516, full set 0.1522 (not lower than C, by 0.0006; within noise); best set C (0.1516). Block values averaged over the 24 orders (×1e-4, positive = helps): covariates +12.2, own position -3.4, leader ties -0.9, neighborhood +6.4. Against the base rate: O alone does not beat it (0.1544), L alone does not beat it (0.1539), N alone beats it (0.1521).
- **Plug-in post-lasso:** C 0.1512, full set 0.1545 (not lower than C, by 0.0033); best set C (0.1512). Block values averaged over the 24 orders (×1e-4, positive = helps): covariates +8.6, own position -19.6, leader ties -5.1, neighborhood +5.3. Against the base rate: O alone does not beat it (0.1560), L alone does not beat it (0.1543), N alone beats it (0.1516).
- **Elastic net:** C 0.1509, full set 0.1510 (not lower than C, by 0.0001; within noise); best set C (0.1509). Block values averaged over the 24 orders (×1e-4, positive = helps): covariates +16.4, own position -0.2, leader ties -0.9, neighborhood +12.2. Against the base rate: O alone does not beat it (0.1541), L alone does not beat it (0.1539), N alone beats it (0.1512).
- **Random forest:** C 0.1509, full set 0.1507 (lower than C, by 0.0002; within noise); best set C+O+N (0.1506). Block values averaged over the 24 orders (×1e-4, positive = helps): covariates +15.1, own position +5.9, leader ties -0.2, neighborhood +10.2. Against the base rate: O alone beats it (0.1534), L alone does not beat it (0.1544), N alone beats it (0.1530).
- **Boosting:** C 0.1507, full set 0.1526 (not lower than C, by 0.0020); best set C (0.1507). Block values averaged over the 24 orders (×1e-4, positive = helps): covariates +11.3, own position +1.7, leader ties -4.4, neighborhood +1.8. Against the base rate: O alone beats it (0.1532), L alone does not beat it (0.1542), N alone beats it (0.1527).

**comparison sample (8,441 non-leaders)** (base-rate Brier 0.1444; village-mean oracle 0.1380, a reference that knows each village's actual take-up):
- **Lasso (CV):** C 0.1412, full set 0.1404 (lower than C, by 0.0008; within noise); best set C+L+N (0.1403). Block values averaged over the 24 orders (×1e-4, positive = helps): covariates +24.5, own position +0.7, leader ties +1.5, neighborhood +11.3. Against the base rate: O alone beats it (0.1443), L alone beats it (0.1442), N alone beats it (0.1423).
- **Relaxed lasso:** C 0.1412, full set 0.1405 (lower than C, by 0.0008; within noise); best set C+L+N (0.1402). Block values averaged over the 24 orders (×1e-4, positive = helps): covariates +24.8, own position -0.1, leader ties +1.8, neighborhood +11.1. Against the base rate: O alone beats it (0.1443), L alone beats it (0.1442), N alone beats it (0.1423).
- **Plug-in post-lasso:** C 0.1413, full set 0.1405 (lower than C, by 0.0008; within noise); best set C+L+N (0.1403). Block values averaged over the 24 orders (×1e-4, positive = helps): covariates +24.4, own position -0.6, leader ties +2.8, neighborhood +10.1. Against the base rate: O alone beats it (0.1444), L alone beats it (0.1443), N alone beats it (0.1428).
- **Elastic net:** C 0.1413, full set 0.1402 (lower than C, by 0.0011); best set C+L+N (0.1399). Block values averaged over the 24 orders (×1e-4, positive = helps): covariates +24.2, own position +2.3, leader ties +2.7, neighborhood +12.0. Against the base rate: O alone beats it (0.1440), L alone beats it (0.1441), N alone beats it (0.1424).
- **Random forest:** C 0.1415, full set 0.1403 (lower than C, by 0.0012); best set C+O+L+N (0.1403). Block values averaged over the 24 orders (×1e-4, positive = helps): covariates +21.9, own position +3.9, leader ties +2.9, neighborhood +11.3. Against the base rate: O alone beats it (0.1438), L alone beats it (0.1442), N alone beats it (0.1432).
- **Boosting:** C 0.1413, full set 0.1397 (lower than C, by 0.0016); best set C+O+L+N (0.1397). Block values averaged over the 24 orders (×1e-4, positive = helps): covariates +24.3, own position +4.6, leader ties +4.3, neighborhood +12.0. Against the base rate: O alone beats it (0.1442), L alone beats it (0.1441), N alone beats it (0.1422).

## Guide to each figure type

### Gain over the base rate, every model × feature set

- **What it shows:** Each cell is base-rate Brier minus the model's Brier for one model (row) and feature set (column).
- **How to read it:** Blue = better than the base rate, red = worse. Read across a row to see which feature sets help a model; down a column to compare models on the same features.
- **What to look for:** Which columns (feature sets) are white or red (no better than guessing the average) and which are blue, and whether the pattern is the same across models.
- **Caution:** Scores differ by about 0.001 just from how villages are assigned to folds, so differences smaller than that are not reliable. Everything here is prediction, not cause and effect.

### AUC, every model × feature set

- **What it shows:** AUC: the chance that a randomly chosen household that took up gets a higher prediction than one that did not.
- **How to read it:** 0.5 = no better than random ordering; 1 = perfect ordering. Darker = higher.
- **What to look for:** How far above 0.5 the values are, and whether sets with network features order households better than covariates alone.
- **Caution:** AUC ignores whether the probabilities are right; Brier is the main score. Scores differ by about 0.001 just from how villages are assigned to folds, so differences smaller than that are not reliable. Everything here is prediction, not cause and effect.

### Gain in log loss over the base rate

- **What it shows:** Same layout as the Brier heatmap, but for log loss, which punishes confident wrong predictions more.
- **How to read it:** Blue = better than the base rate.
- **What to look for:** Whether the ranking of models and sets agrees with Brier; it should, mostly.
- **Caution:** Scores differ by about 0.001 just from how villages are assigned to folds, so differences smaller than that are not reliable. Everything here is prediction, not cause and effect.

### Gain over the base rate in each held-out fold

- **What it shows:** Each dot is one fold's gain over the base rate, for covariates only (circles) and the full set (diamonds).
- **How to read it:** Above the dashed zero line = better than the base rate in that fold.
- **What to look for:** How spread out the dots are compared with the gap between circles (C) and diamonds (full set): if the spread across folds is larger than the gap, the difference is not reliable.
- **Caution:** Scores differ by about 0.001 just from how villages are assigned to folds, so differences smaller than that are not reliable. Everything here is prediction, not cause and effect.

### Held-out Brier score for every feature set

- **What it shows:** Every one of the 15 feature sets and its held-out Brier score: one dot per model in the combined version, one dot per set in the by-model version (fold-by-fold numbers are in the matching scores_by_set table).
- **How to read it:** Further left = lower Brier = better. The dashed line is the base rate; the dotted line is the village-mean oracle, which is what you would get by knowing each village's actual take-up (not a model; a reference for how much is village-level).
- **What to look for:** Which sets sit left of the base rate and by how much; whether sets without covariates (O, L, N and their combinations) beat the base rate; and how far the best set is from the village-mean oracle (the share of village-level variation the models cannot reach).
- **Caution:** Scores differ by about 0.001 just from how villages are assigned to folds, so differences smaller than that are not reliable. Everything here is prediction, not cause and effect.
