Number of the 5 held-out folds in which each model beats the base rate by more than 1e-09 (smaller gains are floating-point noise, e.g. Lasso 1-SE keeping nothing), comparison sample (8,441 non-leaders).

| variant | C | O | L | N | C+O | C+L | C+N | O+L | O+N | L+N | C+O+L | C+O+N | C+L+N | O+L+N | C+O+L+N |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Lasso (CV) | 5 | 4 | 4 | 5 | 5 | 5 | 5 | 3 | 5 | 5 | 5 | 5 | 5 | 5 | 5 |
| Lasso (1-SE) | 2 | 0 | 0 | 2 | 5 | 5 | 4 | 0 | 4 | 2 | 5 | 5 | 5 | 2 | 5 |
| Relaxed lasso | 5 | 4 | 4 | 5 | 5 | 5 | 5 | 3 | 5 | 5 | 5 | 5 | 5 | 5 | 5 |
| Plug-in lasso | 5 | 4 | 4 | 5 | 5 | 5 | 5 | 4 | 5 | 5 | 5 | 5 | 5 | 5 | 5 |
| Plug-in post-lasso | 5 | 3 | 4 | 5 | 5 | 5 | 5 | 3 | 4 | 5 | 5 | 4 | 5 | 4 | 4 |
| Elastic net | 5 | 4 | 4 | 5 | 5 | 5 | 5 | 4 | 5 | 5 | 5 | 5 | 5 | 5 | 5 |
| Random forest | 5 | 3 | 4 | 3 | 5 | 5 | 5 | 4 | 4 | 5 | 5 | 5 | 5 | 5 | 5 |
| Boosting | 5 | 3 | 4 | 4 | 5 | 5 | 5 | 3 | 5 | 5 | 5 | 5 | 5 | 5 | 5 |
