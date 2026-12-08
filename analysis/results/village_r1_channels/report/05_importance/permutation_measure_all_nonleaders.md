Permutation importance by measure: rise in held-out Brier when all its columns are shuffled together (mean over 5 folds × 10 shuffles; higher = the model relies on it more; negative = shuffling it improved held-out predictions, so what the model learned from it does not carry over to new villages). This measures how much the fitted full-set model leans on a group, not what the group adds to prediction: a model without the group can do as well if other features substitute (compare 02_permutations), comparison sample (8,441 non-leaders).

| group | Elastic net | Lasso (CV) | Random forest | Boosting |
|---|---|---|---|---|
| eigenvector | 0.00022 | 0.00032 | 0.00152 | 0.00370 |
| harmonic_closeness | 0.00086 | 0.00097 | 0.00132 | 0.00106 |
| leader_dist_none | 0.00083 | 0.00088 | 0.00001 | 0.00000 |
| leaders_within3 | 0.00004 | -0.00001 | 0.00064 | 0.00084 |
| betweenness | 0.00021 | 0.00017 | 0.00066 | 0.00023 |
| reach2 | 0.00008 | 0.00007 | 0.00030 | 0.00027 |
| leaders_within2 | 0.00033 | 0.00013 | 0.00015 | 0.00001 |
| degree | 0.00002 | 0.00000 | 0.00005 | 0.00004 |
| kcore | 0.00004 | 0.00004 | 0.00003 | -0.00003 |
| avg_nbr_degree | -0.00001 | -0.00005 | 0.00006 | 0.00006 |
| leader_share_nbrs | 0.00003 | 0.00005 | -0.00002 | -0.00004 |
| leader_dist_2 | 0.00000 | 0.00001 | -0.00001 | -0.00001 |
| leaders_within1 | -0.00001 | -0.00000 | -0.00001 | -0.00000 |
| leader_dist_1 | -0.00002 | -0.00000 | -0.00001 | 0.00000 |
| clustering | -0.00003 | -0.00000 | 0.00000 | -0.00002 |
| leader_dist_3plus | -0.00003 | -0.00005 | 0.00001 | -0.00002 |
