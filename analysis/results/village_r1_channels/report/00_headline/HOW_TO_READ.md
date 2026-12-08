# How to read the figures in `00_headline`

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

### Each block's added value, averaged over all 24 orders

- **What it shows:** For each block, how much it lowers the Brier score when added, averaged over every order of adding blocks (its Shapley value). The four bars of a model add up to that model's total gain from the full set.
- **How to read it:** Higher bar = the block adds more. Below zero = adding the block makes predictions worse on average. The thin line on each bar (or the dots in the by-model version) shows the range across the 5 folds.
- **What to look for:** Which blocks are clearly above zero (and in how many folds), and which sit around or below zero. If a block's fold range crosses zero, its value is not distinguishable from noise. See the data summary at the top of this file.
- **Caution:** This is a fair split of credit when blocks overlap; it is not a causal effect. Scores differ by about 0.001 just from how villages are assigned to folds, so differences smaller than that are not reliable. Everything here is prediction, not cause and effect.

### Brier score as blocks are added in one order (one figure per order)

- **What it shows:** One of the 24 possible orders of adding the four feature blocks. The x-axis starts at the base rate (no features) and adds one block at each step, in the order named in the title. The y-axis is the held-out Brier score after each step.
- **How to read it:** Each line is one model (the by-model version shows one model, plus a right panel with each fold's gain over the base rate). A line going down means the block just added improved predictions; going up means it made them worse. The dashed line is the base rate. All 24 figures for a sample share the same y-axis, so you can flip between them.
- **What to look for:** Which step produces the big drop, and whether steps that add own position (O) or leader ties (L) go down, stay flat or go up. Compare orders that start with O or L with orders that start with C: if O and L help only when added first, they carry information that C or N also carry; if they do not help even first, they carry little usable information. The data summary at the top of this file says what happens for the model(s) and sample in this folder.
- **Caution:** A block's step depends on what is already in. That is why there are 24 figures, and why `block_shares` averages each block's step over all 24 orders. Scores differ by about 0.001 just from how villages are assigned to folds, so differences smaller than that are not reliable. Everything here is prediction, not cause and effect.

### The features kept most often

- **What it shows:** The 30 features kept in the most folds by the penalized models on the full set; the block is in brackets.
- **How to read it:** A bar of 1.0 = kept in all 5 folds.
- **What to look for:** Which features are kept in every fold (stable) and which only in some (unstable, possibly swapping with near-copies), and which blocks they come from.
- **Caution:** Selection is unstable with correlated features: a feature kept in 2/5 folds may be swapping with a near-copy.

### Which tie type and which network measure the model keeps

- **What it shows:** Rows are network measures (degree, centrality, steps to a leader, ...), columns are tie types (channels). Each cell is the share of folds in which that feature was kept.
- **How to read it:** Darker = kept more often.
- **What to look for:** Which tie types (columns) and which measures (rows) have dark cells.
- **Caution:** Descriptive. A white cell can still matter if a correlated channel took its place.

### Direction and size of the largest coefficients

- **What it shows:** Standardized coefficients (change in log-odds of take-up per one standard deviation of the feature), averaged over the 5 fold refits; the line spans the lowest and highest fold. Color = block.
- **How to read it:** Right of zero = higher values go with higher predicted take-up; left = lower. A line that crosses zero means the sign flips between folds; a line that ends exactly at zero means the feature was dropped in some folds.
- **What to look for:** Which features push predicted take-up up (right of zero) or down (left), and whether the fold range stays on one side of zero.
- **Caution:** Not causal. With correlated features the weight is split among near-copies, so the size of one coefficient is not the importance of the idea behind it.

### Permutation importance (what the fitted model leans on)

- **What it shows:** How much the held-out Brier score worsens when a whole group of features (a block, a tie type, or one measure across all tie types) is shuffled across households, breaking its link to take-up.
- **How to read it:** Longer bar to the right = the model leans on that group more. Negative = shuffling it improved predictions, so what the model learned from it does not carry over to new villages.
- **What to look for:** Which groups have long bars and which are near zero or negative. Compare with `block_shares`: a group can be leaned on heavily but add nothing, because without it other features would substitute.
- **Caution:** Describes one fitted model, not what drives take-up.

### SHAP summary: how each top feature moves each household's prediction

- **What it shows:** Each dot is one held-out household. Its horizontal position is how much that feature pushes the boosting prediction up (right) or down (left); its color is the feature's value (light = low, dark = high).
- **How to read it:** If dark dots sit on the right, high values of the feature raise predicted take-up.
- **What to look for:** Whether dark (high-value) dots sit on the right (high values raise predicted take-up) or the left (lower it) for each feature.
- **Caution:** Describes the fitted boosting model; see the SHAP caution above.

### Take-up among the households with the highest predictions

- **What it shows:** Actual take-up among the top 10%, 20% and 30% of households ranked by the model, against the overall take-up rate (dashed).
- **How to read it:** Bars above the dashed line = targeting the top-ranked households finds more takers than picking at random. Lift = top take-up ÷ overall.
- **What to look for:** How far the bars rise above the dashed overall rate, and (by-model version: light bars = C, dark bars = full set) whether the full set finds more takers than covariates alone.
- **Caution:** Pooled over held-out folds; households tied at the cutoff are counted fractionally. Scores differ by about 0.001 just from how villages are assigned to folds, so differences smaller than that are not reliable. Everything here is prediction, not cause and effect.

### Results village by village

- **What it shows:** Left: each village's actual take-up (x) against the model's average prediction for it (y), dot size = households. Right: in each held-out village, base-rate Brier minus model Brier (blue = model better), villages sorted by actual take-up.
- **How to read it:** Left: dots on the dashed diagonal = the model gets the village level right; a flat cloud near the dotted mean line = the model predicts every village close to average. Right: bars above zero = the model beats the base rate in that village.
- **What to look for:** Left: how flat the cloud is (flat = predictions barely move with the village's actual level). Right: in how many villages the model beats the base rate, and whether wins concentrate in high- or low-take-up villages.
- **Caution:** Each village is predicted while it is held out, so this is honest; small villages are noisy.

### Would more data help?

- **What it shows:** The elastic net's gain over the base rate when trained on 25%, 50%, 75% and 100% of the training villages, for covariates only and the full set. The band is the range across folds.
- **How to read it:** A line still rising at the right = more villages would likely help; a flat line = more data of the same kind would add little.
- **What to look for:** Whether each line is still rising at the right, and whether the full-set line ends above the covariates-only line.
- **Caution:** One random draw of villages per share, so the points are noisy.

### How close households are to a leader, by type of tie

- **What it shows:** For each tie type, the share of households 1, 2, 3+ steps from the nearest leader, or with no path.
- **How to read it:** Longer dark segment = more households directly tied to a leader through that kind of tie.
- **What to look for:** How long the 1-step segment is in the top bar (any tie) and how much the individual tie types differ.
- **Caution:** Distances run through unsurveyed households too, whose ties are under-measured.
