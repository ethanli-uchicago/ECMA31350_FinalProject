# How to read the figures in `02_permutations/orders_main`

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

## Guide to each figure type

### Brier score as blocks are added in one order (one figure per order)

- **What it shows:** One of the 24 possible orders of adding the four feature blocks. The x-axis starts at the base rate (no features) and adds one block at each step, in the order named in the title. The y-axis is the held-out Brier score after each step.
- **How to read it:** Each line is one model (the by-model version shows one model, plus a right panel with each fold's gain over the base rate). A line going down means the block just added improved predictions; going up means it made them worse. The dashed line is the base rate. All 24 figures for a sample share the same y-axis, so you can flip between them.
- **What to look for:** Which step produces the big drop, and whether steps that add own position (O) or leader ties (L) go down, stay flat or go up. Compare orders that start with O or L with orders that start with C: if O and L help only when added first, they carry information that C or N also carry; if they do not help even first, they carry little usable information. The data summary at the top of this file says what happens for the model(s) and sample in this folder.
- **Caution:** A block's step depends on what is already in. That is why there are 24 figures, and why `block_shares` averages each block's step over all 24 orders. Scores differ by about 0.001 just from how villages are assigned to folds, so differences smaller than that are not reliable. Everything here is prediction, not cause and effect.
