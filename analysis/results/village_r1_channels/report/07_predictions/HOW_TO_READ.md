# How to read the figures in `07_predictions`

Conventions: Brier score is the main score (lower is better). The base rate predicts every household at the training villages' take-up rate; a model must beat it. "Gain" = base-rate Brier − model Brier, so positive = better. C = covariates, O = own network position, L = leader ties, N = neighborhood. Every score is for villages the model never saw. The village-mean oracle (dotted line on Brier axes) is not a model: it predicts each household at its own village's actual take-up, which no model could know for a new village; the gap between the base rate and the oracle is how much accuracy is available just from knowing which village a household is in.

## Guide to each figure type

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

### Do the models agree on who is likely to take up?

- **What it shows:** Rank correlation of predictions between every pair of model × feature set (C or full).
- **How to read it:** 1 = same ordering of households; 0 = unrelated orderings. Darker = more agreement.
- **What to look for:** Whether models agree more on covariates only (C) than on the full set: if adding network features makes models rank households differently, those features mostly add noise.
- **Caution:** Scores differ by about 0.001 just from how villages are assigned to folds, so differences smaller than that are not reliable. Everything here is prediction, not cause and effect.
