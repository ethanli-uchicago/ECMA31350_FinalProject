How often a tuned setting sits at the edge of its grid (a sign the grid may be too narrow). For λ, index 0 = largest λ (nothing kept), 29 = smallest.

| model | sample | setting | runs | at a grid edge | share |
|---|---|---|---|---|---|
| Random forest | main | mtry | 75 | 40 | 0.53 |
| Random forest | main | min_leaf | 75 | 74 | 0.99 |
| Random forest | all_nonleaders | mtry | 75 | 37 | 0.49 |
| Random forest | all_nonleaders | min_leaf | 75 | 73 | 0.97 |
| Boosting | main | num_leaves | 75 | 47 | 0.63 |
| Boosting | all_nonleaders | num_leaves | 75 | 59 | 0.79 |
| Elastic net | main | alpha | 75 | 61 | 0.81 |
| Elastic net | main | lam_index | 75 | 3 | 0.04 |
| Elastic net | all_nonleaders | alpha | 75 | 74 | 0.99 |
| Elastic net | all_nonleaders | lam_index | 75 | 0 | 0.00 |
| Lasso (CV) | main | lam_index | 75 | 5 | 0.07 |
| Lasso (CV) | all_nonleaders | lam_index | 75 | 0 | 0.00 |
| Lasso (1-SE) | main | lam_index | 75 | 63 | 0.84 |
| Lasso (1-SE) | all_nonleaders | lam_index | 75 | 29 | 0.39 |
| Relaxed lasso | main | lam_index | 75 | 6 | 0.08 |
| Relaxed lasso | main | gamma | 75 | 21 | 0.28 |
| Relaxed lasso | all_nonleaders | lam_index | 75 | 0 | 0.00 |
| Relaxed lasso | all_nonleaders | gamma | 75 | 34 | 0.45 |
