Permutation importance by channel: rise in held-out Brier when all its columns are shuffled together (mean over 5 folds × 10 shuffles; higher = the model relies on it more; negative = shuffling it improved held-out predictions, so what the model learned from it does not carry over to new villages). This measures how much the fitted full-set model leans on a group, not what the group adds to prediction: a model without the group can do as well if other features substitute (compare 02_permutations), main sample (3,800 surveyed non-leaders).

| group | Elastic net | Lasso (CV) | Random forest | Boosting |
|---|---|---|---|---|
| giveadvice | 0.00006 | 0.00007 | 0.00031 | 0.00022 |
| visitgo | 0.00006 | 0.00003 | 0.00027 | 0.00025 |
| medic | 0.00018 | 0.00002 | 0.00023 | 0.00009 |
| visitcome | -0.00009 | 0.00013 | 0.00021 | 0.00024 |
| borrowmoney | 0.00016 | 0.00002 | 0.00014 | 0.00015 |
| nonrel | 0.00008 | -0.00023 | 0.00038 | 0.00021 |
| rel | 0.00003 | 0.00006 | 0.00020 | -0.00006 |
| lendmoney | -0.00000 | 0.00000 | 0.00008 | 0.00010 |
| templecompany | 0.00002 | 0.00001 | 0.00003 | 0.00002 |
| keroricecome | -0.00003 | 0.00000 | 0.00003 | -0.00010 |
| keroricego | -0.00001 | 0.00000 | -0.00010 | -0.00032 |
| helpdecision | -0.00004 | -0.00003 | -0.00020 | -0.00043 |
