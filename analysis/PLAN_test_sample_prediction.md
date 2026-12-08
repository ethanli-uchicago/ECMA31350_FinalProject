# Plan: How well do the models predict in the test sample? (classification lines, per-person, per-village)

## Context
The user wants to know how well each model predicts for each person in the held-out villages, without relying on the base rate. The reason: in a new network there may be no base rate to compare against. The longer-run research interest is diffusion in new networks.

The models currently output probabilities, scored by Brier score, log loss and AUC. There is no classification rule. Neural nets are dropped for now (user, 2026-12-04).

**Read-only results already computed (primary sample, B4, village folds).**

At the user's 0.20 line:
- Correct: 66–69%, against 82.5% for predicting 0 for everyone.
- Takers caught: about 45%. Non-takers correct: 70–76%.
- Take-up among flagged households: 25–26%.
- Per-person squared error: takers about 0.64, non-takers about 0.03.

Best line in hindsight (an oracle, not a valid score):
- Balanced accuracy peaks at about 0.60, at c ≈ 0.17–0.18.
- Plain accuracy peaks at 82.5%, by predicting almost everyone as 0.

Top share flagged, with the share set by the training-fold take-up rate (0.169–0.179) and ranked across each fold's held-out villages:
- Correct: 74.4–75.0%, against 71.1% expected from random flagging.
- Squared loss: 0.250–0.256.
- Takers caught: 27–28%, against 17.5% at random.
- Take-up among flagged: 27–28.5%; among unflagged: about 15.2%.
- (An earlier quick figure of 26–29% used the test take-up rate to set the share. It is superseded.)

Village level (43 villages):
- Corr(mean predicted, actual) is 0.22–0.32.
- MAE is about 0.06, no better than the base rate.

## Classification lines (all fixed without test data)
- **User's line: p > 0.20.** This is the user's decision. Squared loss of the 0/1 prediction equals the misclassification rate.
- **Training take-up rate line: p > p̄_train (about 0.175), "more likely than average."** My fill-in.
- **Top-share line.** In each held-out fold, flag the top p̄_train share of households, where p̄_train is the training villages' take-up rate (the targeting use). My fill-in. Two versions:
  - ranked across the fold's held-out villages
  - ranked within each village (closer to targeting one new network; my fill-in, not yet discussed)
  - Both are compared with the random-flagging expectation, p̄² + (1−p̄)² correct and p̄ of takers caught.
- **0.5 line.** Shown only as a reference, to show it predicts almost no one as a taker.
- **Cutoff curve from 0.05 to 0.50.** Descriptive, to show the trade-off. Each line is read as a cost ratio: c corresponds to a missed taker costing (1 − c)/c false alarms.
- **Oracle best line on the test set.** Labelled as an upper bound only, never as a score.

## Metrics per model × block × sample (pooled and per outer fold)
- **Per line:**
  - squared loss of the 0/1 prediction (= misclassification)
  - correct rate
  - takers caught (sensitivity)
  - non-takers correct (specificity)
  - balanced accuracy
  - take-up among flagged (precision) and its lift over p̄_train
  - share flagged
- **Per person:**
  - squared error of the probabilities, split by takers and non-takers
  - AUC as the summary over all lines
- **Per village:** mean predicted vs actual take-up, with correlation and MAE across the 43 held-out villages. This is the "new network" question.

## Build
- **`analysis/models.py`.** Add `cutoff_scores(preds, cutoffs)`, `topshare_scores(preds)` and `village_scores(preds)`.
  - They work from the saved `preds_*.parquet` files, so there are no model refits.
  - p̄_train for each fold comes from the base_rate predictions, which already hold the training-fold rate.
- **`analysis/06_compare_results.ipynb`.** Add a section "How well does each model predict in the test villages?".
  - Regenerate only 06 via the scratchpad `make_analysis_nbs.py 06`, which takes about 5 seconds.
  - Outputs:
    - `scores_cutoff.csv`, `scores_village.csv`
    - `fig_cutoff_curve_B4_{sample}.png`: correct rate, takers caught and take-up among flagged against the cutoff, with lines at 0.175 and 0.20
    - `fig_topshare_by_block_{sample}.png`: take-up among the flagged top share, by block and model, with a reference line at p̄
    - `fig_village_pred_vs_actual_B4_primary.png`: predicted vs actual village take-up with a 45° line, one panel per model
  - Plotting follows the style of notebook 06 and the dataviz rules (fixed colour order, one axis, legend plus selective labels).
- **Docs.**
  - **`methodology_decision_log.md`, new entry "Classification lines and per-person accuracy."**
    - Options and pros/cons: cost-based, average-rate, top-share, inner-CV-tuned (not built: it needs reruns).
    - The user's 0.20 decision; my two fill-ins labelled.
    - Why plain accuracy misleads with 17.5% take-up.
  - **Second new entry, "Village-level prediction (diffusion direction)."** Framed as an open question / future research, with BCDJ 2013 (village take-up and leader diffusion centrality) and 43 villages as the constraint.
  - **README.** How to read the new outputs, and the outputs list.
  - **Notion Part 6.** Sync both entries.

## Deferred (still pending from earlier, not part of this build)
- Selected-feature graphs for the lasso / elastic net. The user chose "lasso/EN only"; the plan was notebook 07, with coefficients converted back to original units.
- Tree importance: FLAGGED.

## Verification
- **Run notebook 06** via nbconvert and confirm it finishes cleanly. It asserts:
  - At cutoff 0.20, the numbers reproduce the read-only figures above.
  - The squared loss of the 0/1 prediction equals 1 − correct rate.
  - The top-share flagged count per fold equals round(p̄_train × n_test).
- **Look at each PNG** for overlapping labels.
- **Report to the user:** the tables at 0.20 and at the average-rate line, the top-share lift, and the village scatter, with the full path of each figure.
