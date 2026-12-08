Permutation importance by measure: rise in held-out Brier when all its columns are shuffled together (mean over 5 folds × 10 shuffles; higher = the model relies on it more; negative = shuffling it improved held-out predictions, so what the model learned from it does not carry over to new villages). This measures how much the fitted full-set model leans on a group, not what the group adds to prediction: a model without the group can do as well if other features substitute (compare 02_permutations), main sample (3,800 surveyed non-leaders).

| group | Elastic net | Lasso (CV) | Random forest | Boosting |
|---|---|---|---|---|
| eigenvector | 0.00024 | 0.00027 | 0.00038 | 0.00069 |
| betweenness | 0.00024 | 0.00020 | 0.00093 | 0.00014 |
| leaders_within3 | 0.00011 | -0.00006 | 0.00062 | 0.00081 |
| reach2 | 0.00003 | 0.00000 | 0.00005 | 0.00020 |
| harmonic_closeness | -0.00004 | -0.00001 | 0.00049 | -0.00017 |
| clustering | 0.00002 | -0.00000 | 0.00010 | 0.00012 |
| degree | 0.00000 | 0.00000 | 0.00008 | 0.00011 |
| leaders_within2 | 0.00005 | 0.00000 | 0.00018 | -0.00004 |
| leader_dist_3plus | 0.00006 | 0.00001 | 0.00000 | 0.00001 |
| leader_dist_none | 0.00002 | 0.00000 | -0.00000 | 0.00000 |
| leaders_within1 | -0.00001 | 0.00000 | 0.00003 | -0.00001 |
| avg_nbr_degree | 0.00011 | -0.00009 | -0.00003 | 0.00001 |
| leader_dist_2 | 0.00000 | 0.00000 | 0.00003 | -0.00004 |
| leader_dist_1 | -0.00001 | 0.00000 | -0.00000 | -0.00003 |
| leader_share_nbrs | -0.00003 | 0.00000 | -0.00000 | -0.00014 |
| kcore | -0.00014 | -0.00011 | -0.00012 | -0.00009 |
