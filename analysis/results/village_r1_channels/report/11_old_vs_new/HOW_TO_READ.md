# How to read the figures in `11_old_vs_new`

Conventions: Brier score is the main score (lower is better). The base rate predicts every household at the training villages' take-up rate; a model must beat it. "Gain" = base-rate Brier − model Brier, so positive = better. C = covariates, O = own network position, L = leader ties, N = neighborhood. Every score is for villages the model never saw. The village-mean oracle (dotted line on Brier axes) is not a model: it predicts each household at its own village's actual take-up, which no model could know for a new village; the gap between the base rate and the oracle is how much accuracy is available just from knowing which village a household is in.

## Guide to each figure type

### With and without the combined layer

- **What it shows:** Full-set Brier for each model in the earlier run (all 251 features including the combined 'any tie' layer) and this run (235, channels only); the gray tick is covariates only.
- **How to read it:** Further left = better. Dashed = base rate.
- **What to look for:** Whether the blue (new) dots sit left of the orange (old) dots, i.e. whether dropping the combined layer improved scores.
- **Caution:** Scores differ by about 0.001 just from how villages are assigned to folds, so differences smaller than that are not reliable. Everything here is prediction, not cause and effect.
