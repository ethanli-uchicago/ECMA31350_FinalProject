# How to read the figures in `09_learning_curve`

Conventions: Brier score is the main score (lower is better). The base rate predicts every household at the training villages' take-up rate; a model must beat it. "Gain" = base-rate Brier − model Brier, so positive = better. C = covariates, O = own network position, L = leader ties, N = neighborhood. Every score is for villages the model never saw. The village-mean oracle (dotted line on Brier axes) is not a model: it predicts each household at its own village's actual take-up, which no model could know for a new village; the gap between the base rate and the oracle is how much accuracy is available just from knowing which village a household is in.

## Guide to each figure type

### Would more data help?

- **What it shows:** The elastic net's gain over the base rate when trained on 25%, 50%, 75% and 100% of the training villages, for covariates only and the full set. The band is the range across folds.
- **How to read it:** A line still rising at the right = more villages would likely help; a flat line = more data of the same kind would add little.
- **What to look for:** Whether each line is still rising at the right, and whether the full-set line ends above the covariates-only line.
- **Caution:** One random draw of villages per share, so the points are noisy.
