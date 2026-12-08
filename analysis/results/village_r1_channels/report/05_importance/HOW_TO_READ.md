# How to read the figures in `05_importance`

Conventions: Brier score is the main score (lower is better). The base rate predicts every household at the training villages' take-up rate; a model must beat it. "Gain" = base-rate Brier − model Brier, so positive = better. C = covariates, O = own network position, L = leader ties, N = neighborhood. Every score is for villages the model never saw. The village-mean oracle (dotted line on Brier axes) is not a model: it predicts each household at its own village's actual take-up, which no model could know for a new village; the gap between the base rate and the oracle is how much accuracy is available just from knowing which village a household is in.

## Guide to each figure type

### Permutation importance (what the fitted model leans on)

- **What it shows:** How much the held-out Brier score worsens when a whole group of features (a block, a tie type, or one measure across all tie types) is shuffled across households, breaking its link to take-up.
- **How to read it:** Longer bar to the right = the model leans on that group more. Negative = shuffling it improved predictions, so what the model learned from it does not carry over to new villages.
- **What to look for:** Which groups have long bars and which are near zero or negative. Compare with `block_shares`: a group can be leaned on heavily but add nothing, because without it other features would substitute.
- **Caution:** Describes one fitted model, not what drives take-up.

### How much each block and tie type moves the boosting predictions

- **What it shows:** For the boosting model, the average size of the contribution of each block's (or channel's) features to a household's prediction, on the log-odds scale.
- **How to read it:** Longer bar = that group moves predictions more, up or down.
- **What to look for:** Whether network blocks move predictions a lot even though they add little to accuracy: that is the model fitting noise.
- **Caution:** The full-set boosting model predicts worse than boosting on covariates alone, so large SHAP values for network features partly reflect overfitting.

### SHAP summary: how each top feature moves each household's prediction

- **What it shows:** Each dot is one held-out household. Its horizontal position is how much that feature pushes the boosting prediction up (right) or down (left); its color is the feature's value (light = low, dark = high).
- **How to read it:** If dark dots sit on the right, high values of the feature raise predicted take-up.
- **What to look for:** Whether dark (high-value) dots sit on the right (high values raise predicted take-up) or the left (lower it) for each feature.
- **Caution:** Describes the fitted boosting model; see the SHAP caution above.

### SHAP dependence for the top features

- **What it shows:** For each of the 6 most important features, the feature's value (x) against its SHAP contribution (y) for every held-out household.
- **How to read it:** An upward cloud = higher values raise predicted take-up; a flat cloud around zero = little effect.
- **What to look for:** The shape: a jump, a slope, or a plateau.
- **Caution:** Describes the fitted boosting model.

### Partial dependence: the shape of the fitted relationship

- **What it shows:** Average predicted take-up when one feature is set to each value for every held-out household, holding their other features as they are. Line = mean over the 5 fold models; band = range across folds.
- **How to read it:** A falling line = higher values of the feature lower predicted take-up. The dashed line is the sample take-up rate.
- **What to look for:** How large the change is (in percentage points of take-up) and whether the band is narrow (the folds agree).
- **Caution:** Not causal: moving one feature while holding correlated ones fixed can create combinations that do not occur in the data.
