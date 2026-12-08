# How to read the figures in `02_permutations`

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

### Each block's added value, averaged over all 24 orders

- **What it shows:** For each block, how much it lowers the Brier score when added, averaged over every order of adding blocks (its Shapley value). The four bars of a model add up to that model's total gain from the full set.
- **How to read it:** Higher bar = the block adds more. Below zero = adding the block makes predictions worse on average. The thin line on each bar (or the dots in the by-model version) shows the range across the 5 folds.
- **What to look for:** Which blocks are clearly above zero (and in how many folds), and which sit around or below zero. If a block's fold range crosses zero, its value is not distinguishable from noise. See the data summary at the top of this file.
- **Caution:** This is a fair split of credit when blocks overlap; it is not a causal effect. Scores differ by about 0.001 just from how villages are assigned to folds, so differences smaller than that are not reliable. Everything here is prediction, not cause and effect.

### A block's added value depending on when it is added

- **What it shows:** For each block, its average gain when it is added 1st, 2nd, 3rd or 4th.
- **How to read it:** A line that falls from left to right means the block helps a lot when added early but little once others are in: it overlaps with the other blocks.
- **What to look for:** A line falling from left to right = the block overlaps with the others (it helps early, little later). A line near zero at every position = the block adds little whenever it enters. A line below zero = adding it hurts.
- **Caution:** Scores differ by about 0.001 just from how villages are assigned to folds, so differences smaller than that are not reliable. Everything here is prediction, not cause and effect.

### All 24 orders in one panel per model (overview)

- **What it shows:** The 24 order figures overlaid, one panel per model, lines colored by the first block added.
- **How to read it:** Every line starts at the base rate (left) and ends at the full set (right); all lines in a panel end at the same point because the full set is the same whatever the order.
- **What to look for:** Whether lines starting with one block (by color) drop at the first step while lines starting with another stay flat. Use the separate order figures for detail.
- **Caution:** Scores differ by about 0.001 just from how villages are assigned to folds, so differences smaller than that are not reliable. Everything here is prediction, not cause and effect.

### Gain from adding one block to each feature set

- **What it shows:** Rows are feature sets (including none); columns are blocks. Each cell is how much the Brier score drops when that column's block is added to that row's set. Blank cells: the block is already in the set.
- **How to read it:** Blue = adding the block helps, red = it hurts, white = no change. The number is the drop in Brier (positive = better).
- **What to look for:** Which columns are blue in which rows. A column that is blue only in rows lacking some other block means the two blocks carry the same information.
- **Caution:** Scores differ by about 0.001 just from how villages are assigned to folds, so differences smaller than that are not reliable. Everything here is prediction, not cause and effect.
