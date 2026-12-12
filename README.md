# Microfinance take-up: data build and analysis

Project by Jackson Giampa, A.K. Kumar, Ethan Li, and Jude Whitten.

The README is not up to date as we have worked on it since it was first generated.

Also, the group lasso is under ethan-scratch still. The other scripts have been compiled by A.K. nicely in the below portion of this README.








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

- `primary_nonleaders_43.parquet` / `.csv`: the primary modelling sample. 8,441 non-leader households in the 43 BCDJ villages, outcome `MF` plus 225 features.
- `primary_surveyed_only.parquet` / `.csv`: the 3,800 surveyed households among them (comparison file; positions are still measured on the whole village web).
- `features_full.parquet` / `.csv`: all 9,598 households in the 43 villages. Filter on `leader` for other samples.
- `feature_dictionary.csv`: one row per feature with group, layer, source, treatment, and a constant-column flag.
- `base_table.parquet`, `network_features.parquet`, `covariates.parquet`, `caste_source.parquet`: intermediate files.

Identifier and flag columns (not features): `village`, `hhid`, `adjmatrix_key`, `MF` (outcome), `leader`. The survey flag `surveyed` is a feature.

Feature groups (225): own network position 104, relation to leaders 78, household covariates 24, neighborhood composition 11, caste 6, survey flags 2. Network features exist for the combined layer and each of the 12 channels (borrow money, lend money, give advice, help decision, kerosene/rice go and come, visit go and come, medical help, temple company, relatives, non-relatives). The combined layer is exactly the union of the 12 channels. The neighborhood features use network neighbors in the combined layer only, not geographic neighbors (the GPS coordinates are not in the data); whether to keep both combined and channels is flagged for discussion.

## Raw data used

- `Data/1. Network Data/Adjacency Matrices/adj_{layer}_HH_vilno_{v}.csv`: symmetric 0/1 household matrices.
- `Data/2. Demographics and Outcomes/household_characteristics.dta`, and caste only from `individual_characteristics.dta`.
- `Matlab Replication/India Networks/MF{v}.csv` (take-up) and `HHhasALeader{v}.csv`.
- `Stata Replication/data/cross_sectional.dta`: BCDJ's 43-village table, used to pick the villages and to check the build.
- Not used: `andRelationships` (nearly empty, wrong size), 6 villages with take-up files that are not in the paper's 43, the person-level matrices, the village panel, and the rest of the individual file.

## Not in the dataset, by decision (see the log)

Peer take-up (neighbors' take-up), village-level summary columns, diffusion centrality, and individual-level covariates other than caste are left out. Individual-level covariates and peer take-up are flagged for later.

## Known caveats

- Networks are symmetrized (tie if either side names the other), so direction is lost. About 46% of households were surveyed.
- Take-up is binary ever-adopted, with no household-level timing.
- Caste is blank for about 30% of households in the household file; after filling from the individual file, about 17% stay UNKNOWN, concentrated in villages that did not record caste.
- The PDF in this folder is the 2012 NBER draft of BCDJ; the published Science article and supplement were read online. What each cited paper says, with quotes and page numbers, is in `literature_notes.md`.

## Analysis

Everything in `analysis/` reads the files in `processed/` and nothing else, so it reruns unchanged when the data build changes. Every choice below is in [`methodology_decision_log.md`](methodology_decision_log.md) (Notion: "Part 6. Methodology decision log"), with the problem, the options, the literature with quotes and pages ([`methods_literature_notes.md`](methods_literature_notes.md), Notion "Part 6b"), and who decided it. Items marked **flagged** are still under discussion; items marked *fill-in* were chosen by me to make the pipeline run and have not been discussed yet.

### What is modelled

- **Outcome:** `MF`, whether the household ever took up microfinance (17.5% in the primary sample).
- **Goal:** prediction on households the model was not fit on, read descriptively. No causal claims and no confidence intervals on single features (Lectures 3–4, p. 9).
- **Samples:** primary (8,441 non-leader households) and the surveyed-only check (3,800 households, to see the survey artifact in degree).
- **Feature blocks**, nested, read from the `group` column of `processed/feature_dictionary.csv`:

| Block | Adds | Features |
|---|---|---|
| B1 | household covariates, caste, survey flags (survey flags in B1 is a fill-in) | 32 |
| B2 | own network position | 136 |
| B3 | relation to leaders | 214 |
| B4 | neighborhood composition (all features) | 225 |

### Models and tuning

All tuning happens inside the training rows of each outer fold (the inner folds). Logit models use standardized features, scaled on training rows only.

- **Baselines** (fill-in): the training base rate, and a near-unpenalized logit on B1.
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

- **Nested cross-validation.** Outer folds only score; inner folds tune. Default: 5 outer and 5 inner folds of **whole villages**, villages dealt so each fold has a similar spread of village take-up, 1 repeat. All models and both samples use the same saved outer folds, so every comparison is on the same held-out households.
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
for nb in 01_setup_folds_baselines 02_lasso_variants 03_elastic_net 04_random_forest 05_boosting 06_compare_results; do
  ../../.venv/bin/python -m jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=-1 $nb.ipynb
done
```

Prefix the loop with `MF_SPLIT=...` or `MF_REPEATS=...` to change the design. Fitted results are cached in `results/`; a notebook reuses them unless the file is deleted (or `force=True` is passed to `run_all`). Delete the results folder after changing the data. Run time with 1 repeat on a 10-core laptop: about 45 minutes (lasso 6, elastic net 8, random forest 25, boosting 5, the rest under a minute). Run time grows roughly in proportion to `MF_REPEATS`.

Each notebook asserts its own checks: every household is in exactly one outer test fold per repeat; no village is in both the training and test rows of a fold (village split); inner folds keep villages apart; every prediction is a probability; the base-rate Brier score is about 0.144; the solver matches scikit-learn and meets the optimality conditions at the plug-in λ.

### Outputs (`analysis/results/{split}_r{repeats}/`)

- `folds.parquet`: outer fold of each household for each repeat.
- `preds_{model}_{sample}_{block}.parquet`: one row per household × variant with the held-out prediction `p`, the outcome, repeat and fold.
- `info_{model}_{sample}_{block}.parquet`: per outer fold, the tuned settings (λ, γ, α, mtry, leaves, trees), the inner-CV loss, and for the penalized logits the number and names of selected features.
- `scores_pooled.csv`, `scores_by_fold.csv`, `block_gains.csv`: the tables in notebook 06.
- `fig_brier_by_block_{sample}.png`, `fig_calibration_B4_primary.png`.

### How to read the results

- **The base rate** is the reference every model is judged against. It is the simplest possible prediction: every held-out household gets the share of households that took up in the training villages (about 17.5%), whatever its features. Its Brier score is 0.175 × 0.825 ≈ 0.144, because the 17.5% who took up are each off by 0.825 and the rest are each off by 0.175. In the surveyed-only file, take-up is 19%, so it scores about 0.154. A useful model must score below it, and "x% better than the base rate" means (base − model) / base. The base rate ranks no one, so its AUC should be 0.5; the pooled 0.47 in the tables is an artifact of the rate differing slightly between folds.
- Scores are for **new villages like these 43** under the village split. They are not the accuracy of one final model and not a forecast for other regions.
- **Block gains are the only "which features matter" output so far.** Which individual features matter is flagged: the lasso keeps one of a group of near-copies (combined layer versus channels) more or less at random, and forest importance is inflated by copies. Do not read the lasso's selected list as the set of predictors.
- Differences of a few thousandths in Brier score between models are within the fold-to-fold spread; check the fold-by-fold tables before calling one model better.

### Results as last run (village folds, 1 repeat)

From `06_compare_results.ipynb`; pooled out-of-fold Brier scores (lower is better).

- **Primary sample.**
  - The base rate scores 0.1445.
  - With covariates, caste and flags only (B1), every model scores 0.1422–0.1425 (lasso 1-SE 0.1437).
  - The best models on all features (B4) score 0.1409–0.1411: elastic net, boosting, CV lasso, relaxed lasso and the forest, within 0.0002 of each other. That is about 2.4% below the base rate.
  - AUC is about 0.62–0.63.
- **Block gains (primary).**
  - Adding own network position (B1→B2) lowers the Brier score by about 0.001 for every model, in 3 to 5 of the 5 folds.
  - Adding leader relations (B2→B3) makes the pooled score slightly worse for every model. It is worse in 3 to 5 of the 5 folds for all models except plug-in post-lasso, which improves in 3.
  - Adding the neighborhood block (B3→B4) helps a little, in 3 to 4 of the 5 folds.
- **Surveyed-only check.**
  - Models barely beat the base rate (0.1538 against about 0.152).
  - Network blocks do not help the lasso variants and hurt post-lasso.
  - Elastic net and the forest hold steady.
  - So the primary-sample network gain may partly reflect the survey artifact (unsurveyed households' low degree). This is worth discussing.
- **Calibration** (B4, primary) is close to the diagonal up to about 0.25 predicted. All models over-predict in the top decile.
- **Overall:** the signal is weak. The models differ by less than the fold-to-fold spread, so no model is clearly best.
- **A quirk:** the base rate's pooled AUC (0.47) is not meaningful (see "How to read the results").
