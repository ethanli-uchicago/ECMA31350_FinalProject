# Microfinance take-up: data build and analysis

Final project, ML in Econ. Question: which household and network features predict whether a household took up microfinance in the BCDJ (2013) villages?

The project has two stages, kept in separate folders:
- **Data build** (`notebooks/`, outputs in `processed/`): builds the modelling dataset. Decisions in [`data_treatment_decision_log.md`](data_treatment_decision_log.md).
- **Analysis** (`analysis/`, outputs in `analysis/results/`): lasso variants, elastic net, random forest and boosted trees, scored by nested cross-validation. Decisions in [`methodology_decision_log.md`](methodology_decision_log.md). See the **Analysis** section below.

To rebuild the dataset from the raw files, follow [`replication_guide.md`](replication_guide.md). It walks through every step, with the code, what each piece does, and the check numbers to compare against.

The feature decisions are summarized in one table, [`feature_decisions_table.md`](feature_decisions_table.md) (CSV copy for Google Sheets: `feature_decisions_table.csv`; also on Notion as "Part 5b. Feature decisions table").

Every data-treatment choice, with the problem, the options, pros and cons, what was decided and the literature used, is in [`data_treatment_decision_log.md`](data_treatment_decision_log.md). The same log is on Notion ("Part 5. Data treatment decision log" under the project page), written with only headings, bullets and bold so it pastes into Google Docs.

## Folder layout

```
final_project/
  README.md
  data_treatment_decision_log.md   decision log (local copy of the Notion page)
  feature_decisions_table.md/.csv  one-table summary of the feature decisions
  diffusion_microfinance.pdf       BCDJ NBER Working Paper 17743 (2012 draft, not the Science version)
  literature_notes.md              what each cited paper says, with quotes and pages (data stage)
  methodology_decision_log.md      decision log for the analysis (local copy of Notion Part 6)
  methods_literature_notes.md      what each methods paper and lecture note says (Notion Part 6b)
  datav4.0/                        raw BCDJ replication data (not modified)
  notebooks/                       DATA BUILD
    helpers.py                     shared functions used by the notebooks
    01_load_base_table.ipynb        household base table (43 villages), outcome, flags, replication check
    02_network_features.ipynb      network features for 13 layers (combined + 12 channels)
    03_covariates.ipynb            household covariates, caste fill, cleaning, encoding
    04_assemble_and_checks.ipynb   neighborhood features, merge, dictionary, checks
  processed/                       outputs (parquet and CSV copies of each modelling file, plus the csv dictionary)
  analysis/                        ANALYSIS (reads only processed/)
    models.py                      shared code: folds, metrics, solver, one function per model, nested-CV driver
    01_setup_folds_baselines.ipynb samples, feature blocks, outer folds and checks, baselines
    02_lasso_variants.ipynb        L1 logit (CV min and 1-SE), relaxed lasso, plug-in and post-lasso
    03_elastic_net.ipynb           elastic-net logit
    04_random_forest.ipynb         random forest (no boosting)
    05_boosting.ipynb              boosted trees (LightGBM)
    06_compare_results.ipynb       score tables, fold-by-fold block gains, figures
    results/{split}_r{repeats}/    saved folds, predictions, tuning info, score tables, figures
```

## How to run the data build

From the repo root, with the project virtual environment:

```
cd final_project/notebooks
../../.venv/bin/python -m jupyter nbconvert --to notebook --execute --inplace 01_load_base_table.ipynb
../../.venv/bin/python -m jupyter nbconvert --to notebook --execute --inplace 02_network_features.ipynb
../../.venv/bin/python -m jupyter nbconvert --to notebook --execute --inplace 03_covariates.ipynb
../../.venv/bin/python -m jupyter nbconvert --to notebook --execute --inplace 04_assemble_and_checks.ipynb
```

Or open them in Jupyter and run top to bottom, in order. Total run time is about a minute. The notebooks assert their own checks, so a clean run means the checks passed.

Environment: Python in `.venv` with pandas, numpy, scipy, scikit-learn, statsmodels, lightgbm, matplotlib, plus networkx, pyarrow and jupyter tooling (added for this build). The analysis needs nothing extra.

## How the tables are joined

Everything is tied together by a household's row position in its village's matrices. The matrices have no labels, so the key files (`key_HH_vilno_{v}.csv`) say which household each row is (by `HHnum_in_village`). `load_base_table` reads them, orders the household file by them, and asserts they match, so row i of every matrix is row i of the base table. In 9 villages household numbers have gaps, so row position and household number differ. The household file joins to the individual file on `(village, hhid)`. Take-up (`MF{v}.csv`) has no ID column and is matched by row order. Notebook 01 ("Does take-up line up with the right household?") backs this with row counts, the leader file's IDs and flags, a row-by-row comparison with BCDJ's own covariate files (100% match on rooms and beds in 42 of 43 villages; village 48's file has a different column layout but its rows line up), BCDJ's own code using the same convention, and the published village take-up rates. It is not a proof: the README describes a take-up dummy keyed by `hhid` that would be, but it is missing from our copy of the data. Details are in the decision log.

## Outputs (`processed/`)

- `main_surveyed_nonleaders.parquet` / `.csv`: **the main modelling sample.** 3,800 surveyed non-leader households in the 43 BCDJ villages, outcome `MF` (18.97%) plus 251 features. Positions are measured on the whole village web (decision 2026-12-05).
- `all_nonleaders.parquet` / `.csv`: all 8,441 non-leader households, surveyed or not (comparison file; take-up 17.50%). Until 2026-12-05 this was the main file, named `primary_nonleaders_43`.
- `features_full.parquet` / `.csv`: all 9,598 households in the 43 villages. Filter on `leader` for other samples.
- `feature_dictionary.csv`: one row per feature with group, layer, source, treatment, and a constant-column flag.
- `base_table.parquet`, `network_features.parquet`, `covariates.parquet`, `caste_source.parquet`: intermediate files.

Identifier and flag columns (not features): `village`, `hhid`, `adjmatrix_key`, `MF` (outcome), `leader`. The survey flag `surveyed` is a feature (constant in the main sample, so the models drop it there).

Feature groups (251): own network position 104, relation to leaders 104, household covariates 24, neighborhood composition 11, caste 6, survey flags 2. Network features exist for the combined layer and each of the 12 channels (borrow money, lend money, give advice, help decision, kerosene/rice go and come, visit go and come, medical help, temple company, relatives, non-relatives). The combined layer is exactly the union of the 12 channels. The neighborhood features use network neighbors in the combined layer only, not geographic neighbors (the GPS coordinates are not in the data); whether to keep both combined and channels is flagged for discussion. Steps to the nearest leader are four 0/1 categories per layer (1, 2, 3 or more, no path), not a number (decision 2026-12-05).

## Raw data used

- `Data/1. Network Data/Adjacency Matrices/adj_{layer}_HH_vilno_{v}.csv`: symmetric 0/1 household matrices.
- `Data/2. Demographics and Outcomes/household_characteristics.dta`, and caste only from `individual_characteristics.dta`.
- `Matlab Replication/India Networks/MF{v}.csv` (take-up) and `HHhasALeader{v}.csv`.
- `Stata Replication/data/cross_sectional.dta`: BCDJ's 43-village table, used to pick the villages and to check the build.
- Not used: `andRelationships` (nearly empty, wrong size), 6 villages with take-up files that are not in the paper's 43, the person-level matrices, the village panel, and the rest of the individual file.

## Not in the dataset, by decision (see the log)

Peer take-up (neighbors' take-up), village-level summary columns, diffusion centrality, and individual-level covariates other than caste are left out. Individual-level covariates and peer take-up are flagged for later.

## Known caveats

- Networks are symmetrized (tie if either side names the other), so direction is lost. About 46% of households were surveyed; the main sample is those households, and the comparison file shows what including the rest does.
- Take-up is binary ever-adopted, with no household-level timing.
- Caste is blank for about 30% of households in the household file; after filling from the individual file, about 17% stay UNKNOWN, concentrated in villages that did not record caste. In the main sample only 10 households are UNKNOWN.
- The PDF in this folder is the 2012 NBER draft of BCDJ; the published Science article and supplement were read online. What each cited paper says, with quotes and page numbers, is in `literature_notes.md`.

## Analysis

Everything in `analysis/` reads the files in `processed/` and nothing else, so it reruns unchanged when the data build changes. Every choice below is in [`methodology_decision_log.md`](methodology_decision_log.md) (Notion: "Part 6. Methodology decision log"), with the problem, the options, the literature with quotes and pages ([`methods_literature_notes.md`](methods_literature_notes.md), Notion "Part 6b"), and who decided it. Items marked **flagged** are still under discussion; items marked *fill-in* were chosen by me to make the pipeline run and have not been discussed yet.

**Start here for the analysis:** `analysis/README.md`, a self-contained explanation of the whole modelling stage (design, every model, with elastic net and boosting in depth, results and a slide outline).

### What is modelled

- **Outcome:** `MF`, whether the household ever took up microfinance (18.97% in the main sample).
- **Goal:** prediction on households the model was not fit on, read descriptively. No causal claims and no confidence intervals on single features (Lectures 3–4, p. 9).
- **Samples:** main = surveyed non-leaders (3,800 households), and the comparison file of all non-leaders (8,441), to see what adding unsurveyed households does.
- **Network layers (decision 2026-12-07):** own-position and leader features use the 12 channels only; the combined layer is left out (`MF_LAYERS=channels`, the default; `MF_LAYERS=all` restores it). Neighborhood features are unchanged (neighbor = tied on any channel). The models use 235 of the 251 features.
- **Feature blocks (decision 2026-12-07):** four parts, read from the `group` column of `processed/feature_dictionary.csv`, and **every non-empty subset** of them (15 feature sets), so every order of adding them (24) can be read off:

| Part | Contents | Features |
|---|---|---|
| C | household covariates, caste, survey flags (survey flags here is a fill-in) | 32 |
| O | own network position, 8 measures × 12 channels | 96 |
| L | leader ties, 8 features × 12 channels (incl. steps to a leader as 1 / 2 / 3+ / none) | 96 |
| N | neighborhood composition | 11 |

Notebook 06 reports each part's added value averaged over the 24 orders (its Shapley value; fill-in), the added value by position, and two direct comparisons (network only vs the base rate; `C+L` vs `C`). The earlier nested blocks B1–B4 (with the combined layer) are in `results/village_r1/`.

### Models and tuning

All tuning happens inside the training rows of each outer fold (the inner folds). Logit models use standardized features, scaled on training rows only.

- **Baselines** (fill-in): the training base rate, and a near-unpenalized logit on C. The village-mean oracle (each household given its village's actual take-up; main 0.1453) is shown as a reference line, not a model.
- **Lasso variants** (all L1-penalized logits, Lecture 6 §1.5):
  - `lasso_cv_min`: λ with the lowest inner-CV log loss.
  - `lasso_cv_1se`: largest λ within one standard error of that minimum (sparser).
  - `relaxed_lasso`: blend γ·lasso + (1−γ)·post-lasso, λ and γ chosen by inner CV.
  - `plugin_lasso` and `plugin_post`: the plug-in λ of `hdm::rlassologit` (no CV), then a logit refit on the selected features.
- **Elastic net:** L1 share α ∈ {0.1, 0.5, 0.9, 0.95, 1} and λ by inner CV (grid is a fill-in).
- **Random forest** (no boosting): mtry ∈ {5, 8, 15, 30, 60}, minimum leaf ∈ {1, 5, 20} by inner CV with 250 trees; final forest 500 trees (fill-ins).
- **Boosted trees** (LightGBM): learning rate 0.05, num_leaves ∈ {4, 8, 16, 32} by inner CV, number of trees by early stopping on the inner validation folds, subsampling 0.8 (fill-ins).
- The penalized logits use a small solver in `models.py` (`fit_logit`, scipy L-BFGS-B, glmnet's objective). It matches scikit-learn's lasso; notebook 02 checks this.

### How models are scored

- **Nested cross-validation.** Outer folds only score; inner folds tune. Default: 5 outer and 5 inner folds of **whole villages**, villages dealt so each fold has a similar spread of village take-up, 1 repeat. All models and both samples use the same saved outer folds, so every comparison is on the same held-out villages. Villages are balanced on the main sample's take-up.
- **This design is flagged.** Your alternative, household-level folds that treat the village as unobserved, is one switch away. Results for each setting go to their own folder:

```
MF_SPLIT=household  ...   # random household folds instead of village folds
MF_REPEATS=5        ...   # repeat the outer split 5 times with different village groupings
```

- **Metrics:** Brier score (primary; the course's held-out MSE applied to a 0/1 outcome), log loss, AUC, and a calibration plot. Inner tuning uses log loss.
- **Comparisons** are fold by fold on the same held-out folds: mean change, range, and how many folds improved. No significance tests (CV standard errors are too small; Bengio and Grandvalet 2004).

### How to run the analysis

After the data build, from the repo root:

```
cd final_project/analysis
for nb in 01_setup_folds_baselines 02_lasso_variants 03_elastic_net 04_random_forest 05_boosting 06_compare_results 07_interpretation 08_report; do
  ../../.venv/bin/python -m jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=-1 $nb.ipynb
done
```

Prefix the loop with `MF_SPLIT=...`, `MF_REPEATS=...` or `MF_LAYERS=all` to change the design. Fitted results are cached in `results/`; a notebook reuses them unless the file is deleted (or `force=True` is passed to `run_all`). Delete the results folder after changing the data. Run time with 1 repeat on a 10-core laptop: about 45 minutes for the old 4 nested blocks; about 3–4 hours for the 15 subsets (the random forest dominates). Run time grows roughly in proportion to `MF_REPEATS`.

Each notebook asserts its own checks: every household is in exactly one outer test fold per repeat; no village is in both the training and test rows of a fold (village split); inner folds keep villages apart; every prediction is a probability; the base-rate Brier score is about 0.154 (main sample); the solver matches scikit-learn and meets the optimality conditions at the plug-in λ.

### Outputs (`analysis/results/{split}_r{repeats}_channels/`; without `_channels` for `MF_LAYERS=all`)

- `folds.parquet`: outer fold of each household for each repeat.
- `preds_{model}_{sample}_{block}.parquet`: one row per household × variant with the held-out prediction `p`, the outcome, repeat and fold.
- `info_{model}_{sample}_{block}.parquet`: per outer fold, the tuned settings (λ, γ, α, mtry, leaves, trees), the inner-CV loss, and for the penalized logits the number and names of selected features.
- `scores_pooled.csv`, `scores_by_fold.csv`, `block_shares.csv` (each part's order-averaged value), `order_paths_by_fold.csv` (all 24 orders): the tables in notebook 06.
- `fig_block_shares_{sample}.png`, `fig_brier_by_set_{sample}.png`, `fig_brier_by_block_{sample}.png` (the C, O, L, N order with base rate and oracle), `fig_calibration_full_main.png`.
- `results/village_r1/`: the 2026-12-05 run with the combined layer and nested blocks B1–B4, kept for comparison.
- `interpret/`: notebook 07's refits (coefficients, permutation importance, SHAP, partial dependence, learning curve, and a check that the refits reproduce the saved predictions).
- `report/`: notebook 08's figure and table pack. There are 12 numbered folders (`00_headline` holds a one-table summary and the key figures), each table is saved as .csv and .md, and `index.md` describes every file. Rebuild with `08_report.ipynb` in about a minute; it refits nothing.
- `results/village_r1_old_primary/`: the earlier run, with all non-leaders as the main sample and the numeric leader distance, kept for comparison.

### How to read the results

- **The base rate** is the reference every model is judged against. It is the simplest possible prediction: every held-out household gets the share of households that took up in the training villages (about 19% in the main sample), whatever its features. Its Brier score is 0.19 × 0.81 ≈ 0.154, because the 19% who took up are each off by 0.81 and the rest are each off by 0.19. In the comparison file, take-up is 17.5%, so it scores about 0.144. A useful model must score below it, and "x% better than the base rate" means (base − model) / base. The base rate ranks no one, so its AUC should be 0.5; the pooled 0.47 in the tables is an artifact of the rate differing slightly between folds.
- Scores are for **new villages like these 43** under the village split. They are not the accuracy of one final model and not a forecast for other regions.
- **Block gains are the only "which features matter" output so far.** Which individual features matter is flagged: the lasso keeps one of a group of near-copies (combined layer versus channels) more or less at random, and forest importance is inflated by copies. Do not read the lasso's selected list as the set of predictors.
- Differences of a few thousandths in Brier score between models are within the fold-to-fold spread; check the fold-by-fold tables before calling one model better.

### Results as last run (2026-12-07: channels only, all 15 sets)

**Results of the 2026-12-07 run** (channels only, all 15 feature sets, village folds, 1 repeat; independently verified: every score recomputed, set C reproduces the old B1 exactly, Shapley shares recomputed). Figures and tables: `analysis/results/village_r1_channels/report/` (see its `index.md`).
- **Against the base rate (main, 0.1538):** covariates alone (C) give 0.1507–0.1516 for the six main models (1.4–2.0% better). The best full-set score is the random forest at 0.1507 (2.0%). The elastic net's full set (0.1510) is no better than its C (0.1509). The village-mean oracle is 0.1453, so the best model gets about a third of the way from the base rate to what knowing each village's rate would give.
- **Each block's share, averaged over all 24 orders (main, drop in Brier):**
  - Covariates: +0.0011 to +0.0016 in every main model.
  - Neighborhood: +0.0005 to +0.0012, except boosting at +0.0002.
  - Own position: −0.0004 to +0.0006. Only the forest is positive, and plug-in post-lasso is −0.0020.
  - Leader ties: −0.0005 to 0.0000 in every model.
  - Fold ranges straddle zero for O, L and N.
- **On their own (main):** own position alone and leader ties alone score at or worse than the base rate. Neighborhood alone is nearly as good as covariates (elastic net 0.1512 against 0.1509), and the network blocks together (O+L+N) beat the base rate in 5/5 folds for the elastic net and the forest. But adding them to C gains nothing. The network information overlaps with what covariates already carry.
- **Comparison sample (all 8,441 non-leaders, base 0.1444):** every block adds a little. Elastic net shares: C +0.0024, N +0.0012, L +0.0003, O +0.0002. The best full set is boosting at 0.1397 (3.3%).
- **Relied on is not the same as needed.** Shuffling own position in the fitted full-set forest raises its Brier by 0.0022, as much as neighborhood. Yet the forest without own position does about as well. When own position is present, the model uses it, but other blocks substitute for it.
- **Which ties the models use (descriptive):** visiting (visit-go, visit-come), give-advice, medical and non-relative channels carry the largest permutation importance. Kerosene/rice and help-decision are near zero or negative, meaning what the model learned from them does not carry over to new villages. Elastic-net coefficients: lower take-up for general caste, private electricity and contacts with private electricity or more beds. Higher take-up for SC households and for eigenvector centrality in the visiting channels.
- **Ranking and lift:** AUC is about 0.58–0.61 pooled and 0.57–0.62 within villages, so the models rank households inside a village as well as across villages. Take-up among the top 20% of predictions is about 24–28%, against 19% overall (lift about 1.3–1.5).
- **Learning curve:** on main the elastic net's gain levels off from about 2,300 training households, with C and the full set equal. On the comparison sample the full set gains more with size, and stays above C.
- **Tuning grids are too narrow** (verification):
  - Forest min_leaf = 20, the largest value, is chosen in 98% of fits, and mtry = 5, the smallest, in about half.
  - Boosting picks the smallest num_leaves = 4 in most fits.
  - The elastic net picks α = 0.1, the most ridge-like value, in 70–84% of fits.
  - Lasso 1-SE keeps nothing in 63/75 main fits, so it is effectively the base rate.
  - Widening these grids is flagged for your decision. It could change the tree models' scores slightly.

- **Interpretation refits** (notebook 07) reproduce the saved predictions exactly. All figures and tables are in `analysis/results/village_r1_channels/report/` (notebook 08, `report.py`; `index.md` lists every file).

### Results of the 2026-12-05 run (combined layer included, nested blocks B1–B4)

From `06_compare_results.ipynb`; pooled out-of-fold Brier scores (lower is better). Main sample = surveyed non-leaders, run on 2026-12-05 with leader distance as categories.

- **Main sample (3,800).**
  - The base rate scores 0.1538.
  - With covariates and caste only (B1), the best models score 0.1507–0.1509 (boosting, lasso CV, elastic net, forest), about 2.0% below the base rate. Lasso 1-SE keeps nothing and stays at the base rate.
  - On all features (B4) the best is the random forest at 0.1503 (2.3% below the base rate), then boosting and elastic net at 0.1513.
  - AUC at B4 is about 0.59–0.61.
- **Block gains (main).** The network blocks add almost nothing here.
  - For the penalized logits each network block makes the score slightly worse; plug-in post-lasso ends at 0.1547, worse than the base rate.
  - Own position (B1→B2) and leader relations (B2→B3) improve in at most 2–4 of 5 folds for any model.
  - Only the forest and boosting gain from the neighborhood block (B3→B4 better in 4 of 5 folds).
- **Comparison file (all 8,441 non-leaders).**
  - Base rate 0.1444; the best at B4 is elastic net at 0.1403 (2.8% below), with the other models at 0.1405–0.1411 (lasso 1-SE 0.1430).
  - Own position (B1→B2) helps a little, about 0.0003–0.0009, in 3–5 of 5 folds; leader relations add nothing.
  - So the network gain seen on all non-leaders does not appear among surveyed households, whose ties are measured directly. It may partly reflect the survey artifact.
- **Compared with the earlier run** (`results/village_r1_old_primary/`): B1 scores, whose features did not change, moved by about 0.001 because the folds are now balanced on the surveyed households. That is as large as any network gain, so differences of this size are not reliable without repeats (`MF_REPEATS=5`).
- **Calibration** plot: `fig_calibration_B4_main.png`.
- **Overall:** the signal is weak, and the models differ by less than the fold-to-fold spread, so no model is clearly best.
- **A quirk:** the base rate's pooled AUC is not meaningful (see "How to read the results").
