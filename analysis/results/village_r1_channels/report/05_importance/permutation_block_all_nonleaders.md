Permutation importance by block: rise in held-out Brier when all its columns are shuffled together (mean over 5 folds × 10 shuffles; higher = the model relies on it more; negative = shuffling it improved held-out predictions, so what the model learned from it does not carry over to new villages). This measures how much the fitted full-set model leans on a group, not what the group adds to prediction: a model without the group can do as well if other features substitute (compare 02_permutations), comparison sample (8,441 non-leaders).

| group | Elastic net | Lasso (CV) | Random forest | Boosting |
|---|---|---|---|---|
| own position | 0.00273 | 0.00284 | 0.00657 | 0.00751 |
| covariates | 0.00516 | 0.00543 | 0.00233 | 0.00306 |
| neighborhood | 0.00146 | 0.00137 | 0.00260 | 0.00281 |
| leader ties | 0.00084 | 0.00082 | 0.00091 | 0.00085 |
