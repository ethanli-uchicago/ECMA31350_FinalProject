# How to read the figures in `08_where_and_whom`

Conventions: Brier score is the main score (lower is better). The base rate predicts every household at the training villages' take-up rate; a model must beat it. "Gain" = base-rate Brier − model Brier, so positive = better. C = covariates, O = own network position, L = leader ties, N = neighborhood. Every score is for villages the model never saw. The village-mean oracle (dotted line on Brier axes) is not a model: it predicts each household at its own village's actual take-up, which no model could know for a new village; the gap between the base rate and the oracle is how much accuracy is available just from knowing which village a household is in.

## Guide to each figure type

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
