# How to read the figures in `03_selection`

Conventions: Brier score is the main score (lower is better). The base rate predicts every household at the training villages' take-up rate; a model must beat it. "Gain" = base-rate Brier − model Brier, so positive = better. C = covariates, O = own network position, L = leader ties, N = neighborhood. Every score is for villages the model never saw. The village-mean oracle (dotted line on Brier axes) is not a model: it predicts each household at its own village's actual take-up, which no model could know for a new village; the gap between the base rate and the oracle is how much accuracy is available just from knowing which village a household is in.

## Guide to each figure type

### How many features each penalized model keeps

- **What it shows:** Average number of features with a non-zero coefficient (over the 5 folds), per model and feature set; available features in brackets.
- **How to read it:** Darker = more features kept.
- **What to look for:** Whether a model keeps almost nothing (it is then essentially the base rate) and how the count grows as blocks are added.
- **Caution:** Keeping a feature does not mean it matters; with correlated features the choice among near-copies is close to arbitrary.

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
