# How to read the figures in `10_sample`

Conventions: Brier score is the main score (lower is better). The base rate predicts every household at the training villages' take-up rate; a model must beat it. "Gain" = base-rate Brier − model Brier, so positive = better. C = covariates, O = own network position, L = leader ties, N = neighborhood. Every score is for villages the model never saw. The village-mean oracle (dotted line on Brier axes) is not a model: it predicts each household at its own village's actual take-up, which no model could know for a new village; the gap between the base rate and the oracle is how much accuracy is available just from knowing which village a household is in.

## Guide to each figure type

### How close households are to a leader, by type of tie

- **What it shows:** For each tie type, the share of households 1, 2, 3+ steps from the nearest leader, or with no path.
- **How to read it:** Longer dark segment = more households directly tied to a leader through that kind of tie.
- **What to look for:** How long the 1-step segment is in the top bar (any tie) and how much the individual tie types differ.
- **Caution:** Distances run through unsurveyed households too, whose ties are under-measured.

### How many ties households have, by type

- **What it shows:** Mean number of ties of each type.
- **How to read it:** Longer bar = more ties of that type.
- **What to look for:** Which tie types are common and which rare.
- **Caution:** Surveyed households' own ties are measured fully; ties to them from unsurveyed households are not.

### Take-up by village

- **What it shows:** Each village's take-up rate, sorted; dashed = the sample rate.
- **How to read it:** The spread of the bars is how much villages differ.
- **What to look for:** How wide the spread is: a large spread means much of what can be predicted is which village a household is in, which the models are not allowed to use directly.
- **Caution:** Small villages are noisy.
