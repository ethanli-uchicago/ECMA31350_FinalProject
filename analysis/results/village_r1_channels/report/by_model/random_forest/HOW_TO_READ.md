# How to read the figures in `by_model/random_forest`

Conventions: Brier score is the main score (lower is better). The base rate predicts every household at the training villages' take-up rate; a model must beat it. "Gain" = base-rate Brier − model Brier, so positive = better. C = covariates, O = own network position, L = leader ties, N = neighborhood. Every score is for villages the model never saw. The village-mean oracle (dotted line on Brier axes) is not a model: it predicts each household at its own village's actual take-up, which no model could know for a new village; the gap between the base rate and the oracle is how much accuracy is available just from knowing which village a household is in.

## What the numbers say for this folder

Differences under about 0.001 in Brier (10 in the ×1e-4 units below) are within the noise from how villages fall into folds.

**main sample (3,800 surveyed non-leaders)** (base-rate Brier 0.1538; village-mean oracle 0.1453, a reference that knows each village's actual take-up):
- **Random forest:** C 0.1509, full set 0.1507 (lower than C, by 0.0002; within noise); best set C+O+N (0.1506). Block values averaged over the 24 orders (×1e-4, positive = helps): covariates +15.1, own position +5.9, leader ties -0.2, neighborhood +10.2. Against the base rate: O alone beats it (0.1534), L alone does not beat it (0.1544), N alone beats it (0.1530).

**comparison sample (8,441 non-leaders)** (base-rate Brier 0.1444; village-mean oracle 0.1380, a reference that knows each village's actual take-up):
- **Random forest:** C 0.1415, full set 0.1403 (lower than C, by 0.0012); best set C+O+L+N (0.1403). Block values averaged over the 24 orders (×1e-4, positive = helps): covariates +21.9, own position +3.9, leader ties +2.9, neighborhood +11.3. Against the base rate: O alone beats it (0.1438), L alone beats it (0.1442), N alone beats it (0.1432).

## Guide to each figure type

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

### A block's added value depending on when it is added

- **What it shows:** For each block, its average gain when it is added 1st, 2nd, 3rd or 4th.
- **How to read it:** A line that falls from left to right means the block helps a lot when added early but little once others are in: it overlaps with the other blocks.
- **What to look for:** A line falling from left to right = the block overlaps with the others (it helps early, little later). A line near zero at every position = the block adds little whenever it enters. A line below zero = adding it hurts.
- **Caution:** Scores differ by about 0.001 just from how villages are assigned to folds, so differences smaller than that are not reliable. Everything here is prediction, not cause and effect.

### Gain from adding one block to each feature set

- **What it shows:** Rows are feature sets (including none); columns are blocks. Each cell is how much the Brier score drops when that column's block is added to that row's set. Blank cells: the block is already in the set.
- **How to read it:** Blue = adding the block helps, red = it hurts, white = no change. The number is the drop in Brier (positive = better).
- **What to look for:** Which columns are blue in which rows. A column that is blue only in rows lacking some other block means the two blocks carry the same information.
- **Caution:** Scores differ by about 0.001 just from how villages are assigned to folds, so differences smaller than that are not reliable. Everything here is prediction, not cause and effect.

### Calibration: are the predicted probabilities right on average?

- **What it shows:** Households are sorted by predicted probability and split into 10 equal groups; each dot is a group's average prediction (x) against its actual take-up (y).
- **How to read it:** Dots on the dashed diagonal = well calibrated. Above the diagonal = the model under-predicts for that group; below = over-predicts.
- **What to look for:** Whether the dots rise from left to right and stay near the diagonal, and how narrow the range of predictions is. In the by-model version, faded circles are covariates only (C) and diamonds the full set.
- **Caution:** Each group has about 380 households (main sample), so a group's actual rate moves by a few points by chance.

### Predicted probabilities for takers and non-takers

- **What it shows:** Histograms of the predicted probability for households that took up (blue) and that did not (red).
- **How to read it:** The more the two histograms are pulled apart, the better the model separates the groups.
- **What to look for:** How much the two histograms overlap; heavy overlap = weak separation.
- **Caution:** Scores differ by about 0.001 just from how villages are assigned to folds, so differences smaller than that are not reliable. Everything here is prediction, not cause and effect.

### Every held-out household on a 0–1 line

- **What it shows:** One dot per household at its predicted probability, split into rows by actual take-up.
- **How to read it:** If the model separated well, the 'took up' dots would sit to the right of the 'did not' dots.
- **What to look for:** Whether the 'took up' dots sit to the right of the 'did not' dots, or both rows cover the same range.
- **Caution:** Scores differ by about 0.001 just from how villages are assigned to folds, so differences smaller than that are not reliable. Everything here is prediction, not cause and effect.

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

### Ranking households inside each village

- **What it shows:** AUC computed separately within each held-out village (one dot per village), for covariates only (left) and the full set (right); the short bar is the mean.
- **How to read it:** Above the dashed 0.5 line = the model orders households in that village better than chance.
- **What to look for:** Where the mean bar sits relative to 0.5 and to the pooled AUC, and whether the full set improves on covariates only.
- **Caution:** Villages have 34–143 households, so each village's AUC is noisy.

### Actual and predicted take-up by subgroup

- **What it shows:** For groups defined by caste, religion, degree (and, in the combined version, steps to a leader): actual take-up (blue, left bar) and the model's mean prediction (right bar). Groups under 30 households are left out of the figure (the combined version's table lists them).
- **How to read it:** Bars of equal height = the model is right on average for that group.
- **What to look for:** Groups where the prediction bar is much closer to the overall rate than the actual bar: the model under-reacts to that group.
- **Caution:** Descriptive; small groups are noisy.

### Permutation importance (what the fitted model leans on)

- **What it shows:** How much the held-out Brier score worsens when a whole group of features (a block, a tie type, or one measure across all tie types) is shuffled across households, breaking its link to take-up.
- **How to read it:** Longer bar to the right = the model leans on that group more. Negative = shuffling it improved predictions, so what the model learned from it does not carry over to new villages.
- **What to look for:** Which groups have long bars and which are near zero or negative. Compare with `block_shares`: a group can be leaned on heavily but add nothing, because without it other features would substitute.
- **Caution:** Describes one fitted model, not what drives take-up.

### Partial dependence: the shape of the fitted relationship

- **What it shows:** Average predicted take-up when one feature is set to each value for every held-out household, holding their other features as they are. Line = mean over the 5 fold models; band = range across folds.
- **How to read it:** A falling line = higher values of the feature lower predicted take-up. The dashed line is the sample take-up rate.
- **What to look for:** How large the change is (in percentage points of take-up) and whether the band is narrow (the folds agree).
- **Caution:** Not causal: moving one feature while holding correlated ones fixed can create combinations that do not occur in the data.
