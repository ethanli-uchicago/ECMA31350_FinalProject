Permutation importance by channel: rise in held-out Brier when all its columns are shuffled together (mean over 5 folds × 10 shuffles; higher = the model relies on it more; negative = shuffling it improved held-out predictions, so what the model learned from it does not carry over to new villages). This measures how much the fitted full-set model leans on a group, not what the group adds to prediction: a model without the group can do as well if other features substitute (compare 02_permutations), comparison sample (8,441 non-leaders).

| group | Elastic net | Lasso (CV) | Random forest | Boosting |
|---|---|---|---|---|
| visitgo | 0.00026 | 0.00034 | 0.00048 | 0.00056 |
| nonrel | 0.00044 | 0.00034 | 0.00039 | 0.00036 |
| giveadvice | 0.00020 | 0.00016 | 0.00054 | 0.00033 |
| visitcome | -0.00002 | 0.00006 | 0.00041 | 0.00076 |
| medic | 0.00024 | 0.00026 | 0.00022 | 0.00011 |
| keroricecome | 0.00019 | 0.00019 | 0.00023 | 0.00017 |
| lendmoney | 0.00018 | 0.00016 | 0.00026 | -0.00002 |
| rel | -0.00001 | -0.00005 | 0.00028 | 0.00021 |
| borrowmoney | 0.00004 | -0.00005 | 0.00012 | 0.00019 |
| helpdecision | -0.00001 | -0.00002 | 0.00021 | -0.00000 |
| templecompany | 0.00001 | 0.00000 | 0.00002 | 0.00001 |
| keroricego | -0.00002 | -0.00001 | -0.00014 | -0.00017 |
