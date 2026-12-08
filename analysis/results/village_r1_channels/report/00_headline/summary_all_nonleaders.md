Headline table, comparison sample (8,441 non-leaders): pooled Brier, % gain over the base rate (0.1444), AUC and folds beating the base rate, for covariates only (C) and the full set (C+O+L+N, 235 features). Village-mean oracle (not a model): 0.1380.

| model | Brier C | % gain C | AUC C | folds beating base C | Brier full | % gain full | AUC full | folds beating base full |
|---|---|---|---|---|---|---|---|---|
| Lasso (CV) | 0.1412 | 2.1899 | 0.6178 | 5/5 | 0.1404 | 2.7458 | 0.6318 | 5/5 |
| Lasso (1-SE) | 0.1438 | 0.4256 | 0.5443 | 2/5 | 0.1430 | 1.0006 | 0.5883 | 5/5 |
| Relaxed lasso | 0.1412 | 2.1873 | 0.6181 | 5/5 | 0.1405 | 2.7218 | 0.6313 | 5/5 |
| Plug-in lasso | 0.1417 | 1.8416 | 0.6125 | 5/5 | 0.1411 | 2.2939 | 0.6255 | 5/5 |
| Plug-in post-lasso | 0.1413 | 2.1658 | 0.6186 | 5/5 | 0.1405 | 2.7315 | 0.6385 | 4/5 |
| Elastic net | 0.1413 | 2.1556 | 0.6182 | 5/5 | 0.1402 | 2.9419 | 0.6340 | 5/5 |
| Random forest | 0.1415 | 2.0418 | 0.6102 | 5/5 | 0.1403 | 2.8713 | 0.6300 | 5/5 |
| Boosting | 0.1413 | 2.1509 | 0.6143 | 5/5 | 0.1397 | 3.2524 | 0.6324 | 5/5 |
