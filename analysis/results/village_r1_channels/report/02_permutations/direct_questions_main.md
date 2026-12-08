Direct comparisons, fold by fold (gain = drop in Brier; positive = the first set is better; a fold counts as improved only if the gain exceeds 1e-09), main sample (3,800 surveyed non-leaders).

| comparison | model | mean gain | min | max | folds improved |
|---|---|---|---|---|---|
| C vs base rate | Lasso (CV) | 0.00286 | 0.00122 | 0.00406 | 5/5 |
| C+L vs C | Lasso (CV) | -0.00031 | -0.00074 | 0.00041 | 1/5 |
| C+N vs C | Lasso (CV) | -0.00038 | -0.00218 | 0.00066 | 2/5 |
| C+O vs C | Lasso (CV) | -0.00034 | -0.00160 | 0.00081 | 2/5 |
| C+O+L+N vs C | Lasso (CV) | -0.00114 | -0.00337 | 0.00044 | 1/5 |
| leader ties only (L) vs base rate | Lasso (CV) | -0.00000 | -0.00075 | 0.00074 | 1/5 |
| neighborhood only (N) vs base rate | Lasso (CV) | 0.00216 | -0.00105 | 0.00427 | 4/5 |
| network only (O+L+N) vs base rate | Lasso (CV) | 0.00150 | -0.00112 | 0.00310 | 4/5 |
| own position only (O) vs base rate | Lasso (CV) | -0.00026 | -0.00270 | 0.00120 | 2/5 |
| C vs base rate | Lasso (1-SE) | 0.00012 | -0.00000 | 0.00058 | 1/5 |
| C+L vs C | Lasso (1-SE) | -0.00000 | -0.00000 | 0.00000 | 0/5 |
| C+N vs C | Lasso (1-SE) | -0.00012 | -0.00062 | 0.00000 | 0/5 |
| C+O vs C | Lasso (1-SE) | 0.00025 | 0.00000 | 0.00069 | 2/5 |
| C+O+L+N vs C | Lasso (1-SE) | -0.00016 | -0.00081 | 0.00000 | 0/5 |
| leader ties only (L) vs base rate | Lasso (1-SE) | -0.00000 | -0.00000 | 0.00000 | 0/5 |
| neighborhood only (N) vs base rate | Lasso (1-SE) | -0.00000 | -0.00000 | 0.00000 | 0/5 |
| network only (O+L+N) vs base rate | Lasso (1-SE) | -0.00001 | -0.00004 | 0.00000 | 0/5 |
| own position only (O) vs base rate | Lasso (1-SE) | -0.00000 | -0.00000 | 0.00000 | 0/5 |
| C vs base rate | Relaxed lasso | 0.00208 | -0.00089 | 0.00428 | 4/5 |
| C+L vs C | Relaxed lasso | -0.00041 | -0.00119 | 0.00000 | 0/5 |
| C+N vs C | Relaxed lasso | -0.00016 | -0.00265 | 0.00166 | 2/5 |
| C+O vs C | Relaxed lasso | -0.00047 | -0.00348 | 0.00065 | 3/5 |
| C+O+L+N vs C | Relaxed lasso | -0.00064 | -0.00126 | 0.00032 | 1/5 |
| leader ties only (L) vs base rate | Relaxed lasso | -0.00009 | -0.00117 | 0.00074 | 1/5 |
| neighborhood only (N) vs base rate | Relaxed lasso | 0.00145 | -0.00402 | 0.00452 | 4/5 |
| network only (O+L+N) vs base rate | Relaxed lasso | 0.00082 | -0.00402 | 0.00339 | 4/5 |
| own position only (O) vs base rate | Relaxed lasso | -0.00047 | -0.00332 | 0.00120 | 1/5 |
| C vs base rate | Plug-in lasso | 0.00258 | 0.00118 | 0.00365 | 5/5 |
| C+L vs C | Plug-in lasso | -0.00041 | -0.00100 | -0.00008 | 0/5 |
| C+N vs C | Plug-in lasso | -0.00030 | -0.00215 | 0.00062 | 2/5 |
| C+O vs C | Plug-in lasso | -0.00034 | -0.00165 | 0.00021 | 1/5 |
| C+O+L+N vs C | Plug-in lasso | -0.00084 | -0.00237 | 0.00033 | 1/5 |
| leader ties only (L) vs base rate | Plug-in lasso | -0.00008 | -0.00067 | 0.00037 | 3/5 |
| neighborhood only (N) vs base rate | Plug-in lasso | 0.00200 | -0.00103 | 0.00373 | 4/5 |
| network only (O+L+N) vs base rate | Plug-in lasso | 0.00140 | -0.00111 | 0.00319 | 4/5 |
| own position only (O) vs base rate | Plug-in lasso | -0.00019 | -0.00194 | 0.00069 | 3/5 |
| C vs base rate | Plug-in post-lasso | 0.00249 | -0.00009 | 0.00372 | 4/5 |
| C+L vs C | Plug-in post-lasso | -0.00076 | -0.00178 | 0.00052 | 1/5 |
| C+N vs C | Plug-in post-lasso | -0.00063 | -0.00393 | 0.00134 | 3/5 |
| C+O vs C | Plug-in post-lasso | -0.00209 | -0.00485 | -0.00010 | 0/5 |
| C+O+L+N vs C | Plug-in post-lasso | -0.00357 | -0.01059 | 0.00069 | 1/5 |
| leader ties only (L) vs base rate | Plug-in post-lasso | -0.00051 | -0.00205 | 0.00087 | 2/5 |
| neighborhood only (N) vs base rate | Plug-in post-lasso | 0.00199 | -0.00163 | 0.00481 | 4/5 |
| network only (O+L+N) vs base rate | Plug-in post-lasso | -0.00035 | -0.00541 | 0.00401 | 3/5 |
| own position only (O) vs base rate | Plug-in post-lasso | -0.00205 | -0.00583 | 0.00059 | 1/5 |
| C vs base rate | Elastic net | 0.00282 | 0.00122 | 0.00405 | 5/5 |
| C+L vs C | Elastic net | -0.00018 | -0.00070 | 0.00072 | 1/5 |
| C+N vs C | Elastic net | -0.00018 | -0.00213 | 0.00065 | 3/5 |
| C+O vs C | Elastic net | -0.00008 | -0.00160 | 0.00173 | 2/5 |
| C+O+L+N vs C | Elastic net | -0.00008 | -0.00104 | 0.00140 | 1/5 |
| leader ties only (L) vs base rate | Elastic net | -0.00014 | -0.00075 | 0.00006 | 1/5 |
| neighborhood only (N) vs base rate | Elastic net | 0.00248 | 0.00046 | 0.00407 | 5/5 |
| network only (O+L+N) vs base rate | Elastic net | 0.00212 | 0.00090 | 0.00383 | 5/5 |
| own position only (O) vs base rate | Elastic net | -0.00023 | -0.00256 | 0.00111 | 2/5 |
| C vs base rate | Random forest | 0.00280 | 0.00121 | 0.00450 | 5/5 |
| C+L vs C | Random forest | -0.00103 | -0.00218 | 0.00071 | 1/5 |
| C+N vs C | Random forest | -0.00018 | -0.00139 | 0.00082 | 3/5 |
| C+O vs C | Random forest | -0.00056 | -0.00425 | 0.00190 | 2/5 |
| C+O+L+N vs C | Random forest | 0.00031 | -0.00188 | 0.00247 | 2/5 |
| leader ties only (L) vs base rate | Random forest | -0.00061 | -0.00224 | 0.00089 | 1/5 |
| neighborhood only (N) vs base rate | Random forest | 0.00068 | -0.00121 | 0.00179 | 4/5 |
| network only (O+L+N) vs base rate | Random forest | 0.00314 | 0.00143 | 0.00662 | 5/5 |
| own position only (O) vs base rate | Random forest | 0.00060 | -0.00264 | 0.00292 | 3/5 |
| C vs base rate | Boosting | 0.00306 | 0.00199 | 0.00422 | 5/5 |
| C+L vs C | Boosting | -0.00144 | -0.00278 | -0.00067 | 0/5 |
| C+N vs C | Boosting | -0.00112 | -0.00296 | 0.00045 | 1/5 |
| C+O vs C | Boosting | -0.00158 | -0.00304 | 0.00043 | 1/5 |
| C+O+L+N vs C | Boosting | -0.00203 | -0.00403 | -0.00069 | 0/5 |
| leader ties only (L) vs base rate | Boosting | -0.00035 | -0.00121 | 0.00024 | 2/5 |
| neighborhood only (N) vs base rate | Boosting | 0.00102 | -0.00069 | 0.00281 | 4/5 |
| network only (O+L+N) vs base rate | Boosting | 0.00198 | -0.00033 | 0.00451 | 4/5 |
| own position only (O) vs base rate | Boosting | 0.00068 | -0.00045 | 0.00248 | 2/5 |
