# How to read the figures in `02_permutations/orders_all_nonleaders`

Conventions: Brier score is the main score (lower is better). The base rate predicts every household at the training villages' take-up rate; a model must beat it. "Gain" = base-rate Brier − model Brier, so positive = better. C = covariates, O = own network position, L = leader ties, N = neighborhood. Every score is for villages the model never saw. The village-mean oracle (dotted line on Brier axes) is not a model: it predicts each household at its own village's actual take-up, which no model could know for a new village; the gap between the base rate and the oracle is how much accuracy is available just from knowing which village a household is in.

## What the numbers say for this folder

Differences under about 0.001 in Brier (10 in the ×1e-4 units below) are within the noise from how villages fall into folds.

**comparison sample (8,441 non-leaders)** (base-rate Brier 0.1444; village-mean oracle 0.1380, a reference that knows each village's actual take-up):
- **Lasso (CV):** C 0.1412, full set 0.1404 (lower than C, by 0.0008; within noise); best set C+L+N (0.1403). Block values averaged over the 24 orders (×1e-4, positive = helps): covariates +24.5, own position +0.7, leader ties +1.5, neighborhood +11.3. Against the base rate: O alone beats it (0.1443), L alone beats it (0.1442), N alone beats it (0.1423).
- **Relaxed lasso:** C 0.1412, full set 0.1405 (lower than C, by 0.0008; within noise); best set C+L+N (0.1402). Block values averaged over the 24 orders (×1e-4, positive = helps): covariates +24.8, own position -0.1, leader ties +1.8, neighborhood +11.1. Against the base rate: O alone beats it (0.1443), L alone beats it (0.1442), N alone beats it (0.1423).
- **Plug-in post-lasso:** C 0.1413, full set 0.1405 (lower than C, by 0.0008; within noise); best set C+L+N (0.1403). Block values averaged over the 24 orders (×1e-4, positive = helps): covariates +24.4, own position -0.6, leader ties +2.8, neighborhood +10.1. Against the base rate: O alone beats it (0.1444), L alone beats it (0.1443), N alone beats it (0.1428).
- **Elastic net:** C 0.1413, full set 0.1402 (lower than C, by 0.0011); best set C+L+N (0.1399). Block values averaged over the 24 orders (×1e-4, positive = helps): covariates +24.2, own position +2.3, leader ties +2.7, neighborhood +12.0. Against the base rate: O alone beats it (0.1440), L alone beats it (0.1441), N alone beats it (0.1424).
- **Random forest:** C 0.1415, full set 0.1403 (lower than C, by 0.0012); best set C+O+L+N (0.1403). Block values averaged over the 24 orders (×1e-4, positive = helps): covariates +21.9, own position +3.9, leader ties +2.9, neighborhood +11.3. Against the base rate: O alone beats it (0.1438), L alone beats it (0.1442), N alone beats it (0.1432).
- **Boosting:** C 0.1413, full set 0.1397 (lower than C, by 0.0016); best set C+O+L+N (0.1397). Block values averaged over the 24 orders (×1e-4, positive = helps): covariates +24.3, own position +4.6, leader ties +4.3, neighborhood +12.0. Against the base rate: O alone beats it (0.1442), L alone beats it (0.1441), N alone beats it (0.1422).

## Guide to each figure type

### Brier score as blocks are added in one order (one figure per order)

- **What it shows:** One of the 24 possible orders of adding the four feature blocks. The x-axis starts at the base rate (no features) and adds one block at each step, in the order named in the title. The y-axis is the held-out Brier score after each step.
- **How to read it:** Each line is one model (the by-model version shows one model, plus a right panel with each fold's gain over the base rate). A line going down means the block just added improved predictions; going up means it made them worse. The dashed line is the base rate. All 24 figures for a sample share the same y-axis, so you can flip between them.
- **What to look for:** Which step produces the big drop, and whether steps that add own position (O) or leader ties (L) go down, stay flat or go up. Compare orders that start with O or L with orders that start with C: if O and L help only when added first, they carry information that C or N also carry; if they do not help even first, they carry little usable information. The data summary at the top of this file says what happens for the model(s) and sample in this folder.
- **Caution:** A block's step depends on what is already in. That is why there are 24 figures, and why `block_shares` averages each block's step over all 24 orders. Scores differ by about 0.001 just from how villages are assigned to folds, so differences smaller than that are not reliable. Everything here is prediction, not cause and effect.
