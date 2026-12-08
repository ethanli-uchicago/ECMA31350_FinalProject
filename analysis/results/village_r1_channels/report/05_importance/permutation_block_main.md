Permutation importance by block: rise in held-out Brier when all its columns are shuffled together (mean over 5 folds × 10 shuffles; higher = the model relies on it more; negative = shuffling it improved held-out predictions, so what the model learned from it does not carry over to new villages). This measures how much the fitted full-set model leans on a group, not what the group adds to prediction: a model without the group can do as well if other features substitute (compare 02_permutations), main sample (3,800 surveyed non-leaders).

| group | Elastic net | Lasso (CV) | Random forest | Boosting |
|---|---|---|---|---|
| covariates | 0.00230 | 0.00236 | 0.00126 | 0.00109 |
| neighborhood | 0.00102 | 0.00047 | 0.00216 | 0.00166 |
| own position | 0.00105 | 0.00047 | 0.00218 | 0.00099 |
| leader ties | 0.00016 | -0.00009 | 0.00093 | 0.00084 |
