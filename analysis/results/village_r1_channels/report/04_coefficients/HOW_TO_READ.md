# How to read the figures in `04_coefficients`

Conventions: Brier score is the main score (lower is better). The base rate predicts every household at the training villages' take-up rate; a model must beat it. "Gain" = base-rate Brier − model Brier, so positive = better. C = covariates, O = own network position, L = leader ties, N = neighborhood. Every score is for villages the model never saw. The village-mean oracle (dotted line on Brier axes) is not a model: it predicts each household at its own village's actual take-up, which no model could know for a new village; the gap between the base rate and the oracle is how much accuracy is available just from knowing which village a household is in.

## Guide to each figure type

### Direction and size of the largest coefficients

- **What it shows:** Standardized coefficients (change in log-odds of take-up per one standard deviation of the feature), averaged over the 5 fold refits; the line spans the lowest and highest fold. Color = block.
- **How to read it:** Right of zero = higher values go with higher predicted take-up; left = lower. A line that crosses zero means the sign flips between folds; a line that ends exactly at zero means the feature was dropped in some folds.
- **What to look for:** Which features push predicted take-up up (right of zero) or down (left), and whether the fold range stays on one side of zero.
- **Caution:** Not causal. With correlated features the weight is split among near-copies, so the size of one coefficient is not the importance of the idea behind it.
