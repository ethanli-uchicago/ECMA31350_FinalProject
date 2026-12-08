Number of the 5 held-out folds in which each model beats the base rate by more than 1e-09 (smaller gains are floating-point noise, e.g. Lasso 1-SE keeping nothing), main sample (3,800 surveyed non-leaders).

| variant | C | O | L | N | C+O | C+L | C+N | O+L | O+N | L+N | C+O+L | C+O+N | C+L+N | O+L+N | C+O+L+N |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Lasso (CV) | 5 | 2 | 1 | 4 | 4 | 5 | 4 | 1 | 4 | 4 | 5 | 4 | 4 | 4 | 4 |
| Lasso (1-SE) | 1 | 0 | 0 | 0 | 2 | 1 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 |
| Relaxed lasso | 4 | 1 | 1 | 4 | 3 | 4 | 4 | 1 | 4 | 4 | 4 | 4 | 4 | 4 | 4 |
| Plug-in lasso | 5 | 3 | 3 | 4 | 5 | 5 | 4 | 2 | 4 | 4 | 5 | 4 | 4 | 4 | 4 |
| Plug-in post-lasso | 4 | 1 | 2 | 4 | 3 | 4 | 4 | 1 | 4 | 3 | 3 | 4 | 3 | 3 | 3 |
| Elastic net | 5 | 2 | 1 | 5 | 5 | 5 | 4 | 2 | 4 | 5 | 5 | 4 | 4 | 5 | 5 |
| Random forest | 5 | 3 | 1 | 4 | 4 | 5 | 4 | 3 | 5 | 5 | 4 | 5 | 5 | 5 | 5 |
| Boosting | 5 | 2 | 2 | 4 | 5 | 5 | 5 | 3 | 4 | 2 | 5 | 4 | 4 | 4 | 3 |
