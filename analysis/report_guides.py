"""Interpretation guides for every figure type in the report pack.

Each figure file is matched to a guide by the start of its file name (GUIDE_PREFIX).
`report.write_index` writes a HOW_TO_READ.md into every folder with the guides for the
figure types in that folder. Conventions used throughout:
- Brier score = mean of (actual take-up − predicted probability)²; lower is better.
- The base rate predicts every household at the training villages' take-up (about 19% in
  the main sample); its Brier score is the bar a model has to beat.
- "Gain" = base-rate Brier − model Brier (or smaller set − larger set): positive = better.
- C = covariates + caste + survey flags; O = own network position; L = leader ties;
  N = neighborhood (who your contacts are). Own position and leader ties are measured on
  each of the 12 tie types (channels) separately.
- Every score is for households in villages the model never saw (village-held-out CV).
"""

COMMON = ("Scores differ by about 0.001 just from how villages are assigned to folds, so differences smaller "
          "than that are not reliable. Everything here is prediction, not cause and effect.")

GUIDES = {
    "order_": {
        "title": "Brier score as blocks are added in one order (one figure per order)",
        "shows": "One of the 24 possible orders of adding the four feature blocks. The x-axis starts at the base rate (no features) and adds one block at each step, in the order named in the title. The y-axis is the held-out Brier score after each step.",
        "read": "Each line is one model (the by-model version shows one model, plus a right panel with each fold's gain over the base rate). A line going down means the block just added improved predictions; going up means it made them worse. The dashed line is the base rate. All 24 figures for a sample share the same y-axis, so you can flip between them.",
        "look": "Which step produces the big drop, and whether steps that add own position (O) or leader ties (L) go down, stay flat or go up. Compare orders that start with O or L with orders that start with C: if O and L help only when added first, they carry information that C or N also carry; if they do not help even first, they carry little usable information. The data summary at the top of this file says what happens for the model(s) and sample in this folder.",
        "caveat": "A block's step depends on what is already in. That is why there are 24 figures, and why `block_shares` averages each block's step over all 24 orders. " + COMMON,
    },
    "fold_gains_": {
        "title": "Right panel of the by-model order figures: gain per fold",
        "shows": "For one model and one order, the gain over the base rate in each of the 5 held-out folds after each step.",
        "read": "Each thin line is one fold (8–9 held-out villages). Above zero = better than the base rate in that fold.",
        "look": "Whether the folds agree. If some folds go up and others down at a step, that step's effect is noise.",
        "caveat": COMMON,
    },
    "all_orders_overview": {
        "title": "All 24 orders in one panel per model (overview)",
        "shows": "The 24 order figures overlaid, one panel per model, lines colored by the first block added.",
        "read": "Every line starts at the base rate (left) and ends at the full set (right); all lines in a panel end at the same point because the full set is the same whatever the order.",
        "look": "Whether lines starting with one block (by color) drop at the first step while lines starting with another stay flat. Use the separate order figures for detail.",
        "caveat": COMMON,
    },
    "block_shares": {
        "title": "Each block's added value, averaged over all 24 orders",
        "shows": "For each block, how much it lowers the Brier score when added, averaged over every order of adding blocks (its Shapley value). The four bars of a model add up to that model's total gain from the full set.",
        "read": "Higher bar = the block adds more. Below zero = adding the block makes predictions worse on average. The thin line on each bar (or the dots in the by-model version) shows the range across the 5 folds.",
        "look": "Which blocks are clearly above zero (and in how many folds), and which sit around or below zero. If a block's fold range crosses zero, its value is not distinguishable from noise. See the data summary at the top of this file.",
        "caveat": "This is a fair split of credit when blocks overlap; it is not a causal effect. " + COMMON,
    },
    "value_by_position": {
        "title": "A block's added value depending on when it is added",
        "shows": "For each block, its average gain when it is added 1st, 2nd, 3rd or 4th.",
        "read": "A line that falls from left to right means the block helps a lot when added early but little once others are in: it overlaps with the other blocks.",
        "look": "A line falling from left to right = the block overlaps with the others (it helps early, little later). A line near zero at every position = the block adds little whenever it enters. A line below zero = adding it hurts.",
        "caveat": COMMON,
    },
    "lattice": {
        "title": "Gain from adding one block to each feature set",
        "shows": "Rows are feature sets (including none); columns are blocks. Each cell is how much the Brier score drops when that column's block is added to that row's set. Blank cells: the block is already in the set.",
        "read": "Blue = adding the block helps, red = it hurts, white = no change. The number is the drop in Brier (positive = better).",
        "look": "Which columns are blue in which rows. A column that is blue only in rows lacking some other block means the two blocks carry the same information.",
        "caveat": COMMON,
    },
    "brier_heatmap": {
        "title": "Gain over the base rate, every model × feature set",
        "shows": "Each cell is base-rate Brier minus the model's Brier for one model (row) and feature set (column).",
        "read": "Blue = better than the base rate, red = worse. Read across a row to see which feature sets help a model; down a column to compare models on the same features.",
        "look": "Which columns (feature sets) are white or red (no better than guessing the average) and which are blue, and whether the pattern is the same across models.",
        "caveat": COMMON,
    },
    "logloss_heatmap": {
        "title": "Gain in log loss over the base rate",
        "shows": "Same layout as the Brier heatmap, but for log loss, which punishes confident wrong predictions more.",
        "read": "Blue = better than the base rate.",
        "look": "Whether the ranking of models and sets agrees with Brier; it should, mostly.",
        "caveat": COMMON,
    },
    "auc_heatmap": {
        "title": "AUC, every model × feature set",
        "shows": "AUC: the chance that a randomly chosen household that took up gets a higher prediction than one that did not.",
        "read": "0.5 = no better than random ordering; 1 = perfect ordering. Darker = higher.",
        "look": "How far above 0.5 the values are, and whether sets with network features order households better than covariates alone.",
        "caveat": "AUC ignores whether the probabilities are right; Brier is the main score. " + COMMON,
    },
    "gain_vs_base_by_fold": {
        "title": "Gain over the base rate in each held-out fold",
        "shows": "Each dot is one fold's gain over the base rate, for covariates only (circles) and the full set (diamonds).",
        "read": "Above the dashed zero line = better than the base rate in that fold.",
        "look": "How spread out the dots are compared with the gap between circles (C) and diamonds (full set): if the spread across folds is larger than the gap, the difference is not reliable.",
        "caveat": COMMON,
    },
    "gain_by_fold": {
        "title": "Gain over the base rate in each held-out fold (one model)",
        "shows": "For one model, each fold's gain over the base rate for C and the full set, in both samples.",
        "read": "Above zero = better than the base rate in that fold. Lines connect the same fold.",
        "look": "Whether adding the network blocks (C → full) helps in most folds or only some.",
        "caveat": COMMON,
    },
    "brier_by_set": {
        "title": "Held-out Brier score for every feature set",
        "shows": "Every one of the 15 feature sets and its held-out Brier score: one dot per model in the combined version, one dot per set in the by-model version (fold-by-fold numbers are in the matching scores_by_set table).",
        "read": "Further left = lower Brier = better. The dashed line is the base rate; the dotted line is the village-mean oracle, which is what you would get by knowing each village's actual take-up (not a model; a reference for how much is village-level).",
        "look": "Which sets sit left of the base rate and by how much; whether sets without covariates (O, L, N and their combinations) beat the base rate; and how far the best set is from the village-mean oracle (the share of village-level variation the models cannot reach).",
        "caveat": COMMON,
    },
    "n_selected": {
        "title": "How many features each penalized model keeps",
        "shows": "Average number of features with a non-zero coefficient (over the 5 folds), per model and feature set; available features in brackets.",
        "read": "Darker = more features kept.",
        "look": "Whether a model keeps almost nothing (it is then essentially the base rate) and how the count grows as blocks are added.",
        "caveat": "Keeping a feature does not mean it matters; with correlated features the choice among near-copies is close to arbitrary.",
    },
    "selection_top30": {
        "title": "The features kept most often",
        "shows": "The 30 features kept in the most folds by the penalized models on the full set; the block is in brackets.",
        "read": "A bar of 1.0 = kept in all 5 folds.",
        "look": "Which features are kept in every fold (stable) and which only in some (unstable, possibly swapping with near-copies), and which blocks they come from.",
        "caveat": "Selection is unstable with correlated features: a feature kept in 2/5 folds may be swapping with a near-copy.",
    },
    "selection_channel_measure": {
        "title": "Which tie type and which network measure the model keeps",
        "shows": "Rows are network measures (degree, centrality, steps to a leader, ...), columns are tie types (channels). Each cell is the share of folds in which that feature was kept.",
        "read": "Darker = kept more often.",
        "look": "Which tie types (columns) and which measures (rows) have dark cells.",
        "caveat": "Descriptive. A white cell can still matter if a correlated channel took its place.",
    },
    "coefficients_top30": {
        "title": "Direction and size of the largest coefficients",
        "shows": "Standardized coefficients (change in log-odds of take-up per one standard deviation of the feature), averaged over the 5 fold refits; the line spans the lowest and highest fold. Color = block.",
        "read": "Right of zero = higher values go with higher predicted take-up; left = lower. A line that crosses zero means the sign flips between folds; a line that ends exactly at zero means the feature was dropped in some folds.",
        "look": "Which features push predicted take-up up (right of zero) or down (left), and whether the fold range stays on one side of zero.",
        "caveat": "Not causal. With correlated features the weight is split among near-copies, so the size of one coefficient is not the importance of the idea behind it.",
    },
    "permutation_": {
        "title": "Permutation importance (what the fitted model leans on)",
        "shows": "How much the held-out Brier score worsens when a whole group of features (a block, a tie type, or one measure across all tie types) is shuffled across households, breaking its link to take-up.",
        "read": "Longer bar to the right = the model leans on that group more. Negative = shuffling it improved predictions, so what the model learned from it does not carry over to new villages.",
        "look": "Which groups have long bars and which are near zero or negative. Compare with `block_shares`: a group can be leaned on heavily but add nothing, because without it other features would substitute.",
        "caveat": "Describes one fitted model, not what drives take-up.",
    },
    "shap_blocks_channels": {
        "title": "How much each block and tie type moves the boosting predictions",
        "shows": "For the boosting model, the average size of the contribution of each block's (or channel's) features to a household's prediction, on the log-odds scale.",
        "read": "Longer bar = that group moves predictions more, up or down.",
        "look": "Whether network blocks move predictions a lot even though they add little to accuracy: that is the model fitting noise.",
        "caveat": "The full-set boosting model predicts worse than boosting on covariates alone, so large SHAP values for network features partly reflect overfitting.",
    },
    "shap_summary": {
        "title": "SHAP summary: how each top feature moves each household's prediction",
        "shows": "Each dot is one held-out household. Its horizontal position is how much that feature pushes the boosting prediction up (right) or down (left); its color is the feature's value (light = low, dark = high).",
        "read": "If dark dots sit on the right, high values of the feature raise predicted take-up.",
        "look": "Whether dark (high-value) dots sit on the right (high values raise predicted take-up) or the left (lower it) for each feature.",
        "caveat": "Describes the fitted boosting model; see the SHAP caution above.",
    },
    "shap_dependence": {
        "title": "SHAP dependence for the top features",
        "shows": "For each of the 6 most important features, the feature's value (x) against its SHAP contribution (y) for every held-out household.",
        "read": "An upward cloud = higher values raise predicted take-up; a flat cloud around zero = little effect.",
        "look": "The shape: a jump, a slope, or a plateau.",
        "caveat": "Describes the fitted boosting model.",
    },
    "partial_dependence": {
        "title": "Partial dependence: the shape of the fitted relationship",
        "shows": "Average predicted take-up when one feature is set to each value for every held-out household, holding their other features as they are. Line = mean over the 5 fold models; band = range across folds.",
        "read": "A falling line = higher values of the feature lower predicted take-up. The dashed line is the sample take-up rate.",
        "look": "How large the change is (in percentage points of take-up) and whether the band is narrow (the folds agree).",
        "caveat": "Not causal: moving one feature while holding correlated ones fixed can create combinations that do not occur in the data.",
    },
    "calibration": {
        "title": "Calibration: are the predicted probabilities right on average?",
        "shows": "Households are sorted by predicted probability and split into 10 equal groups; each dot is a group's average prediction (x) against its actual take-up (y).",
        "read": "Dots on the dashed diagonal = well calibrated. Above the diagonal = the model under-predicts for that group; below = over-predicts.",
        "look": "Whether the dots rise from left to right and stay near the diagonal, and how narrow the range of predictions is. In the by-model version, faded circles are covariates only (C) and diamonds the full set.",
        "caveat": "Each group has about 380 households (main sample), so a group's actual rate moves by a few points by chance.",
    },
    "prediction_distributions": {
        "title": "Predicted probabilities for takers and non-takers",
        "shows": "Histograms of the predicted probability for households that took up (blue) and that did not (red).",
        "read": "The more the two histograms are pulled apart, the better the model separates the groups.",
        "look": "How much the two histograms overlap; heavy overlap = weak separation.",
        "caveat": COMMON,
    },
    "strip": {
        "title": "Every held-out household on a 0–1 line",
        "shows": "One dot per household at its predicted probability, split into rows by actual take-up.",
        "read": "If the model separated well, the 'took up' dots would sit to the right of the 'did not' dots.",
        "look": "Whether the 'took up' dots sit to the right of the 'did not' dots, or both rows cover the same range.",
        "caveat": COMMON,
    },
    "lift": {
        "title": "Take-up among the households with the highest predictions",
        "shows": "Actual take-up among the top 10%, 20% and 30% of households ranked by the model, against the overall take-up rate (dashed).",
        "read": "Bars above the dashed line = targeting the top-ranked households finds more takers than picking at random. Lift = top take-up ÷ overall.",
        "look": "How far the bars rise above the dashed overall rate, and (by-model version: light bars = C, dark bars = full set) whether the full set finds more takers than covariates alone.",
        "caveat": "Pooled over held-out folds; households tied at the cutoff are counted fractionally. " + COMMON,
    },
    "model_agreement": {
        "title": "Do the models agree on who is likely to take up?",
        "shows": "Rank correlation of predictions between every pair of model × feature set (C or full).",
        "read": "1 = same ordering of households; 0 = unrelated orderings. Darker = more agreement.",
        "look": "Whether models agree more on covariates only (C) than on the full set: if adding network features makes models rank households differently, those features mostly add noise.",
        "caveat": COMMON,
    },
    "by_village": {
        "title": "Results village by village",
        "shows": "Left: each village's actual take-up (x) against the model's average prediction for it (y), dot size = households. Right: in each held-out village, base-rate Brier minus model Brier (blue = model better), villages sorted by actual take-up.",
        "read": "Left: dots on the dashed diagonal = the model gets the village level right; a flat cloud near the dotted mean line = the model predicts every village close to average. Right: bars above zero = the model beats the base rate in that village.",
        "look": "Left: how flat the cloud is (flat = predictions barely move with the village's actual level). Right: in how many villages the model beats the base rate, and whether wins concentrate in high- or low-take-up villages.",
        "caveat": "Each village is predicted while it is held out, so this is honest; small villages are noisy.",
    },
    "within_village_auc": {
        "title": "Ranking households inside each village",
        "shows": "AUC computed separately within each held-out village (one dot per village), for covariates only (left) and the full set (right); the short bar is the mean.",
        "read": "Above the dashed 0.5 line = the model orders households in that village better than chance.",
        "look": "Where the mean bar sits relative to 0.5 and to the pooled AUC, and whether the full set improves on covariates only.",
        "caveat": "Villages have 34–143 households, so each village's AUC is noisy.",
    },
    "by_subgroup": {
        "title": "Actual and predicted take-up by subgroup",
        "shows": "For groups defined by caste, religion, degree (and, in the combined version, steps to a leader): actual take-up (blue, left bar) and the model's mean prediction (right bar). Groups under 30 households are left out of the figure (the combined version's table lists them).",
        "read": "Bars of equal height = the model is right on average for that group.",
        "look": "Groups where the prediction bar is much closer to the overall rate than the actual bar: the model under-reacts to that group.",
        "caveat": "Descriptive; small groups are noisy.",
    },
    "learning_curve": {
        "title": "Would more data help?",
        "shows": "The elastic net's gain over the base rate when trained on 25%, 50%, 75% and 100% of the training villages, for covariates only and the full set. The band is the range across folds.",
        "read": "A line still rising at the right = more villages would likely help; a flat line = more data of the same kind would add little.",
        "look": "Whether each line is still rising at the right, and whether the full-set line ends above the covariates-only line.",
        "caveat": "One random draw of villages per share, so the points are noisy.",
    },
    "leader_steps_by_channel": {
        "title": "How close households are to a leader, by type of tie",
        "shows": "For each tie type, the share of households 1, 2, 3+ steps from the nearest leader, or with no path.",
        "read": "Longer dark segment = more households directly tied to a leader through that kind of tie.",
        "look": "How long the 1-step segment is in the top bar (any tie) and how much the individual tie types differ.",
        "caveat": "Distances run through unsurveyed households too, whose ties are under-measured.",
    },
    "degree_by_channel": {
        "title": "How many ties households have, by type",
        "shows": "Mean number of ties of each type.",
        "read": "Longer bar = more ties of that type.",
        "look": "Which tie types are common and which rare.",
        "caveat": "Surveyed households' own ties are measured fully; ties to them from unsurveyed households are not.",
    },
    "takeup_by_village": {
        "title": "Take-up by village",
        "shows": "Each village's take-up rate, sorted; dashed = the sample rate.",
        "read": "The spread of the bars is how much villages differ.",
        "look": "How wide the spread is: a large spread means much of what can be predicted is which village a household is in, which the models are not allowed to use directly.",
        "caveat": "Small villages are noisy.",
    },
    "old_vs_new": {
        "title": "With and without the combined layer",
        "shows": "Full-set Brier for each model in the earlier run (all 251 features including the combined 'any tie' layer) and this run (235, channels only); the gray tick is covariates only.",
        "read": "Further left = better. Dashed = base rate.",
        "look": "Whether the blue (new) dots sit left of the orange (old) dots, i.e. whether dropping the combined layer improved scores.",
        "caveat": COMMON,
    },
}


def guide_for(filename):
    """The guide key whose prefix matches a figure file name (longest match)."""
    name = filename.rsplit("/", 1)[-1]
    hits = [k for k in GUIDES if name.startswith(k)]
    return max(hits, key=len) if hits else None


def render(keys):
    out = []
    for k in keys:
        g = GUIDES[k]
        out += [f"### {g['title']}", "",
                f"- **What it shows:** {g['shows']}",
                f"- **How to read it:** {g['read']}",
                f"- **What to look for:** {g['look']}",
                f"- **Caution:** {g['caveat']}", ""]
    return "\n".join(out)
