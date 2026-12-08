The combined-layer run (2026-12-05, nested B1-B4) against the channels-only run (2026-12-07). C and old B1 are the same features and folds, so they should match.

| sample | model | old B1 (covariates) | new C (same 32 features) | old B4 (with combined layer, 251) | new full set (channels only, 235) | full: new − old |
|---|---|---|---|---|---|---|
| main | Lasso (CV) | 0.1509 | 0.1509 | 0.1523 | 0.1519 | -0.0004 |
| main | Lasso (1-SE) | 0.1537 | 0.1537 | 0.1538 | 0.1538 | 0.0000 |
| main | Relaxed lasso | 0.1516 | 0.1516 | 0.1523 | 0.1522 | -0.0001 |
| main | Plug-in lasso | 0.1511 | 0.1511 | 0.1523 | 0.1519 | -0.0004 |
| main | Plug-in post-lasso | 0.1512 | 0.1512 | 0.1547 | 0.1545 | -0.0002 |
| main | Elastic net | 0.1509 | 0.1509 | 0.1513 | 0.1510 | -0.0003 |
| main | Random forest | 0.1509 | 0.1509 | 0.1503 | 0.1507 | 0.0004 |
| main | Boosting | 0.1507 | 0.1507 | 0.1513 | 0.1526 | 0.0014 |
| all_nonleaders | Lasso (CV) | 0.1412 | 0.1412 | 0.1406 | 0.1404 | -0.0001 |
| all_nonleaders | Lasso (1-SE) | 0.1438 | 0.1438 | 0.1430 | 0.1430 | -0.0000 |
| all_nonleaders | Relaxed lasso | 0.1412 | 0.1412 | 0.1405 | 0.1405 | -0.0001 |
| all_nonleaders | Plug-in lasso | 0.1417 | 0.1417 | 0.1411 | 0.1411 | -0.0000 |
| all_nonleaders | Plug-in post-lasso | 0.1413 | 0.1413 | 0.1408 | 0.1405 | -0.0003 |
| all_nonleaders | Elastic net | 0.1413 | 0.1413 | 0.1403 | 0.1402 | -0.0001 |
| all_nonleaders | Random forest | 0.1415 | 0.1415 | 0.1406 | 0.1403 | -0.0003 |
| all_nonleaders | Boosting | 0.1413 | 0.1413 | 0.1406 | 0.1397 | -0.0009 |
