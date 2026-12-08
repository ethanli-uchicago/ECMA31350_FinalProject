Direct comparisons, fold by fold (gain = drop in Brier; positive = the first set is better; a fold counts as improved only if the gain exceeds 1e-09), comparison sample (8,441 non-leaders).

| comparison | model | mean gain | min | max | folds improved |
|---|---|---|---|---|---|
| C vs base rate | Lasso (CV) | 0.00311 | 0.00193 | 0.00430 | 5/5 |
| C+L vs C | Lasso (CV) | 0.00049 | -0.00109 | 0.00119 | 4/5 |
| C+N vs C | Lasso (CV) | 0.00030 | -0.00074 | 0.00131 | 4/5 |
| C+O vs C | Lasso (CV) | 0.00050 | -0.00073 | 0.00164 | 3/5 |
| C+O+L+N vs C | Lasso (CV) | 0.00069 | -0.00138 | 0.00253 | 3/5 |
| leader ties only (L) vs base rate | Lasso (CV) | 0.00019 | -0.00113 | 0.00070 | 4/5 |
| neighborhood only (N) vs base rate | Lasso (CV) | 0.00197 | 0.00054 | 0.00422 | 5/5 |
| network only (O+L+N) vs base rate | Lasso (CV) | 0.00207 | 0.00044 | 0.00463 | 5/5 |
| own position only (O) vs base rate | Lasso (CV) | 0.00011 | -0.00153 | 0.00126 | 4/5 |
| C vs base rate | Lasso (1-SE) | 0.00061 | -0.00000 | 0.00161 | 2/5 |
| C+L vs C | Lasso (1-SE) | 0.00079 | -0.00000 | 0.00169 | 4/5 |
| C+N vs C | Lasso (1-SE) | 0.00025 | -0.00029 | 0.00088 | 3/5 |
| C+O vs C | Lasso (1-SE) | 0.00091 | 0.00004 | 0.00152 | 5/5 |
| C+O+L+N vs C | Lasso (1-SE) | 0.00083 | 0.00004 | 0.00155 | 5/5 |
| leader ties only (L) vs base rate | Lasso (1-SE) | -0.00000 | -0.00000 | 0.00000 | 0/5 |
| neighborhood only (N) vs base rate | Lasso (1-SE) | 0.00006 | -0.00000 | 0.00030 | 2/5 |
| network only (O+L+N) vs base rate | Lasso (1-SE) | 0.00022 | -0.00000 | 0.00060 | 2/5 |
| own position only (O) vs base rate | Lasso (1-SE) | -0.00000 | -0.00000 | 0.00000 | 0/5 |
| C vs base rate | Relaxed lasso | 0.00310 | 0.00166 | 0.00452 | 5/5 |
| C+L vs C | Relaxed lasso | 0.00056 | -0.00094 | 0.00140 | 4/5 |
| C+N vs C | Relaxed lasso | 0.00028 | -0.00074 | 0.00109 | 4/5 |
| C+O vs C | Relaxed lasso | 0.00051 | -0.00070 | 0.00154 | 3/5 |
| C+O+L+N vs C | Relaxed lasso | 0.00067 | -0.00138 | 0.00222 | 3/5 |
| leader ties only (L) vs base rate | Relaxed lasso | 0.00020 | -0.00133 | 0.00084 | 4/5 |
| neighborhood only (N) vs base rate | Relaxed lasso | 0.00195 | 0.00054 | 0.00421 | 5/5 |
| network only (O+L+N) vs base rate | Relaxed lasso | 0.00204 | 0.00054 | 0.00454 | 5/5 |
| own position only (O) vs base rate | Relaxed lasso | 0.00010 | -0.00153 | 0.00126 | 4/5 |
| C vs base rate | Plug-in lasso | 0.00266 | 0.00182 | 0.00301 | 5/5 |
| C+L vs C | Plug-in lasso | 0.00049 | -0.00025 | 0.00090 | 4/5 |
| C+N vs C | Plug-in lasso | -0.00005 | -0.00064 | 0.00024 | 3/5 |
| C+O vs C | Plug-in lasso | 0.00059 | -0.00034 | 0.00117 | 4/5 |
| C+O+L+N vs C | Plug-in lasso | 0.00060 | -0.00056 | 0.00143 | 3/5 |
| leader ties only (L) vs base rate | Plug-in lasso | 0.00027 | -0.00040 | 0.00054 | 4/5 |
| neighborhood only (N) vs base rate | Plug-in lasso | 0.00098 | 0.00036 | 0.00190 | 5/5 |
| network only (O+L+N) vs base rate | Plug-in lasso | 0.00152 | 0.00075 | 0.00283 | 5/5 |
| own position only (O) vs base rate | Plug-in lasso | 0.00022 | -0.00073 | 0.00061 | 4/5 |
| C vs base rate | Plug-in post-lasso | 0.00305 | 0.00132 | 0.00466 | 5/5 |
| C+L vs C | Plug-in post-lasso | 0.00058 | -0.00177 | 0.00151 | 4/5 |
| C+N vs C | Plug-in post-lasso | 0.00008 | -0.00158 | 0.00127 | 3/5 |
| C+O vs C | Plug-in post-lasso | 0.00043 | -0.00123 | 0.00204 | 3/5 |
| C+O+L+N vs C | Plug-in post-lasso | 0.00062 | -0.00390 | 0.00341 | 3/5 |
| leader ties only (L) vs base rate | Plug-in post-lasso | 0.00014 | -0.00225 | 0.00119 | 4/5 |
| neighborhood only (N) vs base rate | Plug-in post-lasso | 0.00148 | 0.00007 | 0.00357 | 5/5 |
| network only (O+L+N) vs base rate | Plug-in post-lasso | 0.00216 | -0.00029 | 0.00617 | 4/5 |
| own position only (O) vs base rate | Plug-in post-lasso | 0.00000 | -0.00199 | 0.00161 | 3/5 |
| C vs base rate | Elastic net | 0.00305 | 0.00193 | 0.00435 | 5/5 |
| C+L vs C | Elastic net | 0.00050 | -0.00116 | 0.00119 | 4/5 |
| C+N vs C | Elastic net | 0.00040 | -0.00031 | 0.00134 | 4/5 |
| C+O vs C | Elastic net | 0.00064 | -0.00096 | 0.00158 | 4/5 |
| C+O+L+N vs C | Elastic net | 0.00107 | -0.00033 | 0.00248 | 4/5 |
| leader ties only (L) vs base rate | Elastic net | 0.00034 | -0.00087 | 0.00103 | 4/5 |
| neighborhood only (N) vs base rate | Elastic net | 0.00182 | 0.00054 | 0.00422 | 5/5 |
| network only (O+L+N) vs base rate | Elastic net | 0.00239 | 0.00086 | 0.00471 | 5/5 |
| own position only (O) vs base rate | Elastic net | 0.00040 | -0.00134 | 0.00139 | 4/5 |
| C vs base rate | Random forest | 0.00290 | 0.00144 | 0.00401 | 5/5 |
| C+L vs C | Random forest | 0.00013 | -0.00234 | 0.00192 | 4/5 |
| C+N vs C | Random forest | 0.00069 | -0.00072 | 0.00195 | 3/5 |
| C+O vs C | Random forest | 0.00033 | -0.00147 | 0.00197 | 4/5 |
| C+O+L+N vs C | Random forest | 0.00110 | -0.00036 | 0.00362 | 3/5 |
| leader ties only (L) vs base rate | Random forest | 0.00017 | -0.00181 | 0.00130 | 4/5 |
| neighborhood only (N) vs base rate | Random forest | 0.00101 | -0.00088 | 0.00353 | 3/5 |
| network only (O+L+N) vs base rate | Random forest | 0.00260 | 0.00019 | 0.00561 | 5/5 |
| own position only (O) vs base rate | Random forest | 0.00057 | -0.00086 | 0.00189 | 3/5 |
| C vs base rate | Boosting | 0.00305 | 0.00197 | 0.00422 | 5/5 |
| C+L vs C | Boosting | 0.00055 | -0.00131 | 0.00188 | 4/5 |
| C+N vs C | Boosting | 0.00010 | -0.00051 | 0.00148 | 1/5 |
| C+O vs C | Boosting | 0.00053 | -0.00228 | 0.00263 | 3/5 |
| C+O+L+N vs C | Boosting | 0.00147 | -0.00099 | 0.00413 | 4/5 |
| leader ties only (L) vs base rate | Boosting | 0.00026 | -0.00092 | 0.00106 | 4/5 |
| neighborhood only (N) vs base rate | Boosting | 0.00205 | -0.00022 | 0.00412 | 4/5 |
| network only (O+L+N) vs base rate | Boosting | 0.00238 | 0.00033 | 0.00512 | 5/5 |
| own position only (O) vs base rate | Boosting | 0.00026 | -0.00140 | 0.00125 | 3/5 |
