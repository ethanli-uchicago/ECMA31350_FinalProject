# Microfinance take-up: dataset build

Final project, ML in Econ. Question: which household and network features predict whether a household took up microfinance in the BCDJ (2013) villages? This folder builds the modelling dataset. Modelling (logit, lasso / elastic net / ridge, random forest) comes next and is not in here yet.

Every data-treatment choice, with the problem, the options, pros and cons, what was decided and the literature used, is in [`data_treatment_decision_log.md`](data_treatment_decision_log.md). The same log is on Notion ("Part 5. Data treatment decision log" under the project page), written with only headings, bullets and bold so it pastes into Google Docs.

## Folder layout

```
final_project/
  README.md
  data_treatment_decision_log.md   decision log (local copy of the Notion page)
  diffusion_microfinance.pdf       BCDJ paper (working-paper version)
  datav4.0/                        raw BCDJ replication data (not modified)
  notebooks/
    helpers.py                     shared functions used by the notebooks
    01_load_base_table.ipynb        household base table (43 villages), outcome, flags, replication check
    02_network_features.ipynb      network features for 13 layers (combined + 12 channels)
    03_covariates.ipynb            household covariates, caste fill, cleaning, encoding
    04_assemble_and_checks.ipynb   neighborhood features, merge, dictionary, checks
  processed/                       outputs (parquet and CSV copies of each modelling file, plus the csv dictionary)
```

## How to run

From the repo root, with the project virtual environment:

```
cd final_project/notebooks
../../.venv/bin/python -m jupyter nbconvert --to notebook --execute --inplace 01_load_base_table.ipynb
../../.venv/bin/python -m jupyter nbconvert --to notebook --execute --inplace 02_network_features.ipynb
../../.venv/bin/python -m jupyter nbconvert --to notebook --execute --inplace 03_covariates.ipynb
../../.venv/bin/python -m jupyter nbconvert --to notebook --execute --inplace 04_assemble_and_checks.ipynb
```

Or open them in Jupyter and run top to bottom, in order. Total run time is about a minute. The notebooks assert their own checks, so a clean run means the checks passed.

Environment: Python in `.venv` with pandas, numpy, scipy, scikit-learn, statsmodels, lightgbm, plus networkx, pyarrow and jupyter tooling (added for this build).

## How the tables are joined

Everything is tied together by a household's row position in its village's matrices. The matrices have no labels, so the key files (`key_HH_vilno_{v}.csv`) say which household each row is (by `HHnum_in_village`). `load_base_table` reads them, orders the household file by them, and asserts they match, so row i of every matrix is row i of the base table. In 9 villages household numbers have gaps, so row position and household number differ. The household file joins to the individual file on `(village, hhid)`. Take-up (`MF{v}.csv`) has no ID column and is matched by row order. Notebook 01 ("Does take-up line up with the right household?") backs this with row counts, the leader file's IDs and flags, a row-by-row comparison with BCDJ's own covariate files (100% match on rooms and beds in 42 of 43 villages; village 48's file has a different column layout but its rows line up), BCDJ's own code using the same convention, and the published village take-up rates. It is not a proof: the README describes a take-up dummy keyed by `hhid` that would be, but it is missing from our copy of the data. Details are in the decision log.

## Outputs (`processed/`)

- `primary_nonleaders_43.parquet` / `.csv`: the primary modelling sample. 8,441 non-leader households in the 43 BCDJ villages, outcome `MF` plus 225 features.
- `primary_surveyed_only.parquet` / `.csv`: the 3,800 surveyed households among them (comparison file; positions are still measured on the whole village web).
- `features_full.parquet` / `.csv`: all 9,598 households in the 43 villages. Filter on `leader` for other samples.
- `feature_dictionary.csv`: one row per feature with group, layer, source, treatment, and a constant-column flag.
- `base_table.parquet`, `network_features.parquet`, `covariates.parquet`, `caste_source.parquet`: intermediate files.

Identifier and flag columns (not features): `village`, `hhid`, `adjmatrix_key`, `MF` (outcome), `leader`. The survey flag `surveyed` is a feature.

Feature groups (225): own network position 104, relation to leaders 78, household covariates 24, neighborhood composition 11, caste 6, survey flags 2. Network features exist for the combined layer and each of the 12 channels (borrow money, lend money, give advice, help decision, kerosene/rice go and come, visit go and come, medical help, temple company, relatives, non-relatives).

## Raw data used

- `Data/1. Network Data/Adjacency Matrices/adj_{layer}_HH_vilno_{v}.csv`: symmetric 0/1 household matrices.
- `Data/2. Demographics and Outcomes/household_characteristics.dta`, and caste only from `individual_characteristics.dta`.
- `Matlab Replication/India Networks/MF{v}.csv` (take-up) and `HHhasALeader{v}.csv`.
- `Stata Replication/data/cross_sectional.dta`: BCDJ's 43-village table, used to pick the villages and to check the build.
- Not used: `andRelationships` (nearly empty, wrong size), 6 villages with take-up files that are not in the paper's 43, the person-level matrices, the village panel, and the rest of the individual file.

## Not in the dataset, by decision (see the log)

Peer take-up (neighbors' take-up), village-level summary columns, diffusion centrality, and individual-level covariates other than caste are left out. Individual-level covariates and peer take-up are flagged for later.

## Rules for the modelling stage

- **Split by village.** Use grouped cross-validation on `village`, never random folds. Cluster standard errors by village.
- **Standardize inside each training fold.** Features are saved unscaled.
- **Read network features with the survey artifact in mind.** Unsurveyed households have mechanically lower degree (mean 4.1 vs 14.4). Compare against the surveyed-only file.
- **Categoricals have one 0/1 column per category.** Plain lasso and elastic-net results depend on this coding; consider group lasso.
- **Everything is descriptive.** The data are one snapshot and leaders were chosen by the bank. No causal claims.

## Known caveats

- Networks are symmetrized (tie if either side names the other), so direction is lost. About 46% of households were surveyed.
- Take-up is binary ever-adopted, with no household-level timing.
- Caste is blank for about 30% of households in the household file; after filling from the individual file, about 17% stay UNKNOWN, concentrated in villages that did not record caste.
- Details of BCDJ (2013) come from text extracted by script from the PDF in this folder; the open items are in the decision log.
