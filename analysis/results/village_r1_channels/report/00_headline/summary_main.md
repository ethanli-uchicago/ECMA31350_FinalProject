Headline table, main sample (3,800 surveyed non-leaders): pooled Brier, % gain over the base rate (0.1538), AUC and folds beating the base rate, for covariates only (C) and the full set (C+O+L+N, 235 features). Village-mean oracle (not a model): 0.1453.

| model | Brier C | % gain C | AUC C | folds beating base C | Brier full | % gain full | AUC full | folds beating base full |
|---|---|---|---|---|---|---|---|---|
| Lasso (CV) | 0.1509 | 1.8953 | 0.6058 | 5/5 | 0.1519 | 1.1979 | 0.5922 | 4/5 |
| Lasso (1-SE) | 0.1537 | 0.0657 | 0.5083 | 1/5 | 0.1538 | -0.0260 | 0.5070 | 0/5 |
| Relaxed lasso | 0.1516 | 1.4096 | 0.5915 | 4/5 | 0.1522 | 0.9931 | 0.5871 | 4/5 |
| Plug-in lasso | 0.1511 | 1.7123 | 0.5997 | 5/5 | 0.1519 | 1.1927 | 0.5877 | 4/5 |
| Plug-in post-lasso | 0.1512 | 1.6972 | 0.6048 | 4/5 | 0.1545 | -0.4525 | 0.5868 | 3/5 |
| Elastic net | 0.1509 | 1.8712 | 0.6052 | 5/5 | 0.1510 | 1.8282 | 0.6055 | 5/5 |
| Random forest | 0.1509 | 1.8616 | 0.6024 | 5/5 | 0.1507 | 1.9996 | 0.6012 | 5/5 |
| Boosting | 0.1507 | 2.0304 | 0.6077 | 5/5 | 0.1526 | 0.7427 | 0.5776 | 3/5 |
