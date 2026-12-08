Pooled Brier after each step, for every order and model, comparison sample (8,441 non-leaders). Each step cell gives the feature set reached at that step and its Brier score.

| order | model | base rate | step 1 | step 2 | step 3 | step 4 |
|---|---|---|---|---|---|---|
| 01: C > O > L > N | Lasso (CV) | 0.1444 | C: 0.1412 | C+O: 0.1407 | C+O+L: 0.1407 | C+O+L+N: 0.1404 |
| 01: C > O > L > N | Relaxed lasso | 0.1444 | C: 0.1412 | C+O: 0.1407 | C+O+L: 0.1408 | C+O+L+N: 0.1405 |
| 01: C > O > L > N | Plug-in post-lasso | 0.1444 | C: 0.1413 | C+O: 0.1408 | C+O+L: 0.1410 | C+O+L+N: 0.1405 |
| 01: C > O > L > N | Elastic net | 0.1444 | C: 0.1413 | C+O: 0.1406 | C+O+L: 0.1406 | C+O+L+N: 0.1402 |
| 01: C > O > L > N | Random forest | 0.1444 | C: 0.1415 | C+O: 0.1411 | C+O+L: 0.1411 | C+O+L+N: 0.1403 |
| 01: C > O > L > N | Boosting | 0.1444 | C: 0.1413 | C+O: 0.1408 | C+O+L: 0.1405 | C+O+L+N: 0.1397 |
| 02: C > O > N > L | Lasso (CV) | 0.1444 | C: 0.1412 | C+O: 0.1407 | C+O+N: 0.1404 | C+O+L+N: 0.1404 |
| 02: C > O > N > L | Relaxed lasso | 0.1444 | C: 0.1412 | C+O: 0.1407 | C+O+N: 0.1404 | C+O+L+N: 0.1405 |
| 02: C > O > N > L | Plug-in post-lasso | 0.1444 | C: 0.1413 | C+O: 0.1408 | C+O+N: 0.1406 | C+O+L+N: 0.1405 |
| 02: C > O > N > L | Elastic net | 0.1444 | C: 0.1413 | C+O: 0.1406 | C+O+N: 0.1401 | C+O+L+N: 0.1402 |
| 02: C > O > N > L | Random forest | 0.1444 | C: 0.1415 | C+O: 0.1411 | C+O+N: 0.1403 | C+O+L+N: 0.1403 |
| 02: C > O > N > L | Boosting | 0.1444 | C: 0.1413 | C+O: 0.1408 | C+O+N: 0.1405 | C+O+L+N: 0.1397 |
| 03: C > L > O > N | Lasso (CV) | 0.1444 | C: 0.1412 | C+L: 0.1408 | C+O+L: 0.1407 | C+O+L+N: 0.1404 |
| 03: C > L > O > N | Relaxed lasso | 0.1444 | C: 0.1412 | C+L: 0.1407 | C+O+L: 0.1408 | C+O+L+N: 0.1405 |
| 03: C > L > O > N | Plug-in post-lasso | 0.1444 | C: 0.1413 | C+L: 0.1407 | C+O+L: 0.1410 | C+O+L+N: 0.1405 |
| 03: C > L > O > N | Elastic net | 0.1444 | C: 0.1413 | C+L: 0.1408 | C+O+L: 0.1406 | C+O+L+N: 0.1402 |
| 03: C > L > O > N | Random forest | 0.1444 | C: 0.1415 | C+L: 0.1414 | C+O+L: 0.1411 | C+O+L+N: 0.1403 |
| 03: C > L > O > N | Boosting | 0.1444 | C: 0.1413 | C+L: 0.1408 | C+O+L: 0.1405 | C+O+L+N: 0.1397 |
| 04: C > L > N > O | Lasso (CV) | 0.1444 | C: 0.1412 | C+L: 0.1408 | C+L+N: 0.1403 | C+O+L+N: 0.1404 |
| 04: C > L > N > O | Relaxed lasso | 0.1444 | C: 0.1412 | C+L: 0.1407 | C+L+N: 0.1402 | C+O+L+N: 0.1405 |
| 04: C > L > N > O | Plug-in post-lasso | 0.1444 | C: 0.1413 | C+L: 0.1407 | C+L+N: 0.1403 | C+O+L+N: 0.1405 |
| 04: C > L > N > O | Elastic net | 0.1444 | C: 0.1413 | C+L: 0.1408 | C+L+N: 0.1399 | C+O+L+N: 0.1402 |
| 04: C > L > N > O | Random forest | 0.1444 | C: 0.1415 | C+L: 0.1414 | C+L+N: 0.1403 | C+O+L+N: 0.1403 |
| 04: C > L > N > O | Boosting | 0.1444 | C: 0.1413 | C+L: 0.1408 | C+L+N: 0.1408 | C+O+L+N: 0.1397 |
| 05: C > N > O > L | Lasso (CV) | 0.1444 | C: 0.1412 | C+N: 0.1409 | C+O+N: 0.1404 | C+O+L+N: 0.1404 |
| 05: C > N > O > L | Relaxed lasso | 0.1444 | C: 0.1412 | C+N: 0.1409 | C+O+N: 0.1404 | C+O+L+N: 0.1405 |
| 05: C > N > O > L | Plug-in post-lasso | 0.1444 | C: 0.1413 | C+N: 0.1411 | C+O+N: 0.1406 | C+O+L+N: 0.1405 |
| 05: C > N > O > L | Elastic net | 0.1444 | C: 0.1413 | C+N: 0.1408 | C+O+N: 0.1401 | C+O+L+N: 0.1402 |
| 05: C > N > O > L | Random forest | 0.1444 | C: 0.1415 | C+N: 0.1407 | C+O+N: 0.1403 | C+O+L+N: 0.1403 |
| 05: C > N > O > L | Boosting | 0.1444 | C: 0.1413 | C+N: 0.1411 | C+O+N: 0.1405 | C+O+L+N: 0.1397 |
| 06: C > N > L > O | Lasso (CV) | 0.1444 | C: 0.1412 | C+N: 0.1409 | C+L+N: 0.1403 | C+O+L+N: 0.1404 |
| 06: C > N > L > O | Relaxed lasso | 0.1444 | C: 0.1412 | C+N: 0.1409 | C+L+N: 0.1402 | C+O+L+N: 0.1405 |
| 06: C > N > L > O | Plug-in post-lasso | 0.1444 | C: 0.1413 | C+N: 0.1411 | C+L+N: 0.1403 | C+O+L+N: 0.1405 |
| 06: C > N > L > O | Elastic net | 0.1444 | C: 0.1413 | C+N: 0.1408 | C+L+N: 0.1399 | C+O+L+N: 0.1402 |
| 06: C > N > L > O | Random forest | 0.1444 | C: 0.1415 | C+N: 0.1407 | C+L+N: 0.1403 | C+O+L+N: 0.1403 |
| 06: C > N > L > O | Boosting | 0.1444 | C: 0.1413 | C+N: 0.1411 | C+L+N: 0.1408 | C+O+L+N: 0.1397 |
| 07: O > C > L > N | Lasso (CV) | 0.1444 | O: 0.1443 | C+O: 0.1407 | C+O+L: 0.1407 | C+O+L+N: 0.1404 |
| 07: O > C > L > N | Relaxed lasso | 0.1444 | O: 0.1443 | C+O: 0.1407 | C+O+L: 0.1408 | C+O+L+N: 0.1405 |
| 07: O > C > L > N | Plug-in post-lasso | 0.1444 | O: 0.1444 | C+O: 0.1408 | C+O+L: 0.1410 | C+O+L+N: 0.1405 |
| 07: O > C > L > N | Elastic net | 0.1444 | O: 0.1440 | C+O: 0.1406 | C+O+L: 0.1406 | C+O+L+N: 0.1402 |
| 07: O > C > L > N | Random forest | 0.1444 | O: 0.1438 | C+O: 0.1411 | C+O+L: 0.1411 | C+O+L+N: 0.1403 |
| 07: O > C > L > N | Boosting | 0.1444 | O: 0.1442 | C+O: 0.1408 | C+O+L: 0.1405 | C+O+L+N: 0.1397 |
| 08: O > C > N > L | Lasso (CV) | 0.1444 | O: 0.1443 | C+O: 0.1407 | C+O+N: 0.1404 | C+O+L+N: 0.1404 |
| 08: O > C > N > L | Relaxed lasso | 0.1444 | O: 0.1443 | C+O: 0.1407 | C+O+N: 0.1404 | C+O+L+N: 0.1405 |
| 08: O > C > N > L | Plug-in post-lasso | 0.1444 | O: 0.1444 | C+O: 0.1408 | C+O+N: 0.1406 | C+O+L+N: 0.1405 |
| 08: O > C > N > L | Elastic net | 0.1444 | O: 0.1440 | C+O: 0.1406 | C+O+N: 0.1401 | C+O+L+N: 0.1402 |
| 08: O > C > N > L | Random forest | 0.1444 | O: 0.1438 | C+O: 0.1411 | C+O+N: 0.1403 | C+O+L+N: 0.1403 |
| 08: O > C > N > L | Boosting | 0.1444 | O: 0.1442 | C+O: 0.1408 | C+O+N: 0.1405 | C+O+L+N: 0.1397 |
| 09: O > L > C > N | Lasso (CV) | 0.1444 | O: 0.1443 | O+L: 0.1441 | C+O+L: 0.1407 | C+O+L+N: 0.1404 |
| 09: O > L > C > N | Relaxed lasso | 0.1444 | O: 0.1443 | O+L: 0.1442 | C+O+L: 0.1408 | C+O+L+N: 0.1405 |
| 09: O > L > C > N | Plug-in post-lasso | 0.1444 | O: 0.1444 | O+L: 0.1446 | C+O+L: 0.1410 | C+O+L+N: 0.1405 |
| 09: O > L > C > N | Elastic net | 0.1444 | O: 0.1440 | O+L: 0.1440 | C+O+L: 0.1406 | C+O+L+N: 0.1402 |
| 09: O > L > C > N | Random forest | 0.1444 | O: 0.1438 | O+L: 0.1434 | C+O+L: 0.1411 | C+O+L+N: 0.1403 |
| 09: O > L > C > N | Boosting | 0.1444 | O: 0.1442 | O+L: 0.1439 | C+O+L: 0.1405 | C+O+L+N: 0.1397 |
| 10: O > L > N > C | Lasso (CV) | 0.1444 | O: 0.1443 | O+L: 0.1441 | O+L+N: 0.1422 | C+O+L+N: 0.1404 |
| 10: O > L > N > C | Relaxed lasso | 0.1444 | O: 0.1443 | O+L: 0.1442 | O+L+N: 0.1422 | C+O+L+N: 0.1405 |
| 10: O > L > N > C | Plug-in post-lasso | 0.1444 | O: 0.1444 | O+L: 0.1446 | O+L+N: 0.1420 | C+O+L+N: 0.1405 |
| 10: O > L > N > C | Elastic net | 0.1444 | O: 0.1440 | O+L: 0.1440 | O+L+N: 0.1419 | C+O+L+N: 0.1402 |
| 10: O > L > N > C | Random forest | 0.1444 | O: 0.1438 | O+L: 0.1434 | O+L+N: 0.1416 | C+O+L+N: 0.1403 |
| 10: O > L > N > C | Boosting | 0.1444 | O: 0.1442 | O+L: 0.1439 | O+L+N: 0.1419 | C+O+L+N: 0.1397 |
| 11: O > N > C > L | Lasso (CV) | 0.1444 | O: 0.1443 | O+N: 0.1418 | C+O+N: 0.1404 | C+O+L+N: 0.1404 |
| 11: O > N > C > L | Relaxed lasso | 0.1444 | O: 0.1443 | O+N: 0.1422 | C+O+N: 0.1404 | C+O+L+N: 0.1405 |
| 11: O > N > C > L | Plug-in post-lasso | 0.1444 | O: 0.1444 | O+N: 0.1426 | C+O+N: 0.1406 | C+O+L+N: 0.1405 |
| 11: O > N > C > L | Elastic net | 0.1444 | O: 0.1440 | O+N: 0.1417 | C+O+N: 0.1401 | C+O+L+N: 0.1402 |
| 11: O > N > C > L | Random forest | 0.1444 | O: 0.1438 | O+N: 0.1419 | C+O+N: 0.1403 | C+O+L+N: 0.1403 |
| 11: O > N > C > L | Boosting | 0.1444 | O: 0.1442 | O+N: 0.1419 | C+O+N: 0.1405 | C+O+L+N: 0.1397 |
| 12: O > N > L > C | Lasso (CV) | 0.1444 | O: 0.1443 | O+N: 0.1418 | O+L+N: 0.1422 | C+O+L+N: 0.1404 |
| 12: O > N > L > C | Relaxed lasso | 0.1444 | O: 0.1443 | O+N: 0.1422 | O+L+N: 0.1422 | C+O+L+N: 0.1405 |
| 12: O > N > L > C | Plug-in post-lasso | 0.1444 | O: 0.1444 | O+N: 0.1426 | O+L+N: 0.1420 | C+O+L+N: 0.1405 |
| 12: O > N > L > C | Elastic net | 0.1444 | O: 0.1440 | O+N: 0.1417 | O+L+N: 0.1419 | C+O+L+N: 0.1402 |
| 12: O > N > L > C | Random forest | 0.1444 | O: 0.1438 | O+N: 0.1419 | O+L+N: 0.1416 | C+O+L+N: 0.1403 |
| 12: O > N > L > C | Boosting | 0.1444 | O: 0.1442 | O+N: 0.1419 | O+L+N: 0.1419 | C+O+L+N: 0.1397 |
| 13: L > C > O > N | Lasso (CV) | 0.1444 | L: 0.1442 | C+L: 0.1408 | C+O+L: 0.1407 | C+O+L+N: 0.1404 |
| 13: L > C > O > N | Relaxed lasso | 0.1444 | L: 0.1442 | C+L: 0.1407 | C+O+L: 0.1408 | C+O+L+N: 0.1405 |
| 13: L > C > O > N | Plug-in post-lasso | 0.1444 | L: 0.1443 | C+L: 0.1407 | C+O+L: 0.1410 | C+O+L+N: 0.1405 |
| 13: L > C > O > N | Elastic net | 0.1444 | L: 0.1441 | C+L: 0.1408 | C+O+L: 0.1406 | C+O+L+N: 0.1402 |
| 13: L > C > O > N | Random forest | 0.1444 | L: 0.1442 | C+L: 0.1414 | C+O+L: 0.1411 | C+O+L+N: 0.1403 |
| 13: L > C > O > N | Boosting | 0.1444 | L: 0.1441 | C+L: 0.1408 | C+O+L: 0.1405 | C+O+L+N: 0.1397 |
| 14: L > C > N > O | Lasso (CV) | 0.1444 | L: 0.1442 | C+L: 0.1408 | C+L+N: 0.1403 | C+O+L+N: 0.1404 |
| 14: L > C > N > O | Relaxed lasso | 0.1444 | L: 0.1442 | C+L: 0.1407 | C+L+N: 0.1402 | C+O+L+N: 0.1405 |
| 14: L > C > N > O | Plug-in post-lasso | 0.1444 | L: 0.1443 | C+L: 0.1407 | C+L+N: 0.1403 | C+O+L+N: 0.1405 |
| 14: L > C > N > O | Elastic net | 0.1444 | L: 0.1441 | C+L: 0.1408 | C+L+N: 0.1399 | C+O+L+N: 0.1402 |
| 14: L > C > N > O | Random forest | 0.1444 | L: 0.1442 | C+L: 0.1414 | C+L+N: 0.1403 | C+O+L+N: 0.1403 |
| 14: L > C > N > O | Boosting | 0.1444 | L: 0.1441 | C+L: 0.1408 | C+L+N: 0.1408 | C+O+L+N: 0.1397 |
| 15: L > O > C > N | Lasso (CV) | 0.1444 | L: 0.1442 | O+L: 0.1441 | C+O+L: 0.1407 | C+O+L+N: 0.1404 |
| 15: L > O > C > N | Relaxed lasso | 0.1444 | L: 0.1442 | O+L: 0.1442 | C+O+L: 0.1408 | C+O+L+N: 0.1405 |
| 15: L > O > C > N | Plug-in post-lasso | 0.1444 | L: 0.1443 | O+L: 0.1446 | C+O+L: 0.1410 | C+O+L+N: 0.1405 |
| 15: L > O > C > N | Elastic net | 0.1444 | L: 0.1441 | O+L: 0.1440 | C+O+L: 0.1406 | C+O+L+N: 0.1402 |
| 15: L > O > C > N | Random forest | 0.1444 | L: 0.1442 | O+L: 0.1434 | C+O+L: 0.1411 | C+O+L+N: 0.1403 |
| 15: L > O > C > N | Boosting | 0.1444 | L: 0.1441 | O+L: 0.1439 | C+O+L: 0.1405 | C+O+L+N: 0.1397 |
| 16: L > O > N > C | Lasso (CV) | 0.1444 | L: 0.1442 | O+L: 0.1441 | O+L+N: 0.1422 | C+O+L+N: 0.1404 |
| 16: L > O > N > C | Relaxed lasso | 0.1444 | L: 0.1442 | O+L: 0.1442 | O+L+N: 0.1422 | C+O+L+N: 0.1405 |
| 16: L > O > N > C | Plug-in post-lasso | 0.1444 | L: 0.1443 | O+L: 0.1446 | O+L+N: 0.1420 | C+O+L+N: 0.1405 |
| 16: L > O > N > C | Elastic net | 0.1444 | L: 0.1441 | O+L: 0.1440 | O+L+N: 0.1419 | C+O+L+N: 0.1402 |
| 16: L > O > N > C | Random forest | 0.1444 | L: 0.1442 | O+L: 0.1434 | O+L+N: 0.1416 | C+O+L+N: 0.1403 |
| 16: L > O > N > C | Boosting | 0.1444 | L: 0.1441 | O+L: 0.1439 | O+L+N: 0.1419 | C+O+L+N: 0.1397 |
| 17: L > N > C > O | Lasso (CV) | 0.1444 | L: 0.1442 | L+N: 0.1420 | C+L+N: 0.1403 | C+O+L+N: 0.1404 |
| 17: L > N > C > O | Relaxed lasso | 0.1444 | L: 0.1442 | L+N: 0.1419 | C+L+N: 0.1402 | C+O+L+N: 0.1405 |
| 17: L > N > C > O | Plug-in post-lasso | 0.1444 | L: 0.1443 | L+N: 0.1418 | C+L+N: 0.1403 | C+O+L+N: 0.1405 |
| 17: L > N > C > O | Elastic net | 0.1444 | L: 0.1441 | L+N: 0.1418 | C+L+N: 0.1399 | C+O+L+N: 0.1402 |
| 17: L > N > C > O | Random forest | 0.1444 | L: 0.1442 | L+N: 0.1416 | C+L+N: 0.1403 | C+O+L+N: 0.1403 |
| 17: L > N > C > O | Boosting | 0.1444 | L: 0.1441 | L+N: 0.1418 | C+L+N: 0.1408 | C+O+L+N: 0.1397 |
| 18: L > N > O > C | Lasso (CV) | 0.1444 | L: 0.1442 | L+N: 0.1420 | O+L+N: 0.1422 | C+O+L+N: 0.1404 |
| 18: L > N > O > C | Relaxed lasso | 0.1444 | L: 0.1442 | L+N: 0.1419 | O+L+N: 0.1422 | C+O+L+N: 0.1405 |
| 18: L > N > O > C | Plug-in post-lasso | 0.1444 | L: 0.1443 | L+N: 0.1418 | O+L+N: 0.1420 | C+O+L+N: 0.1405 |
| 18: L > N > O > C | Elastic net | 0.1444 | L: 0.1441 | L+N: 0.1418 | O+L+N: 0.1419 | C+O+L+N: 0.1402 |
| 18: L > N > O > C | Random forest | 0.1444 | L: 0.1442 | L+N: 0.1416 | O+L+N: 0.1416 | C+O+L+N: 0.1403 |
| 18: L > N > O > C | Boosting | 0.1444 | L: 0.1441 | L+N: 0.1418 | O+L+N: 0.1419 | C+O+L+N: 0.1397 |
| 19: N > C > O > L | Lasso (CV) | 0.1444 | N: 0.1423 | C+N: 0.1409 | C+O+N: 0.1404 | C+O+L+N: 0.1404 |
| 19: N > C > O > L | Relaxed lasso | 0.1444 | N: 0.1423 | C+N: 0.1409 | C+O+N: 0.1404 | C+O+L+N: 0.1405 |
| 19: N > C > O > L | Plug-in post-lasso | 0.1444 | N: 0.1428 | C+N: 0.1411 | C+O+N: 0.1406 | C+O+L+N: 0.1405 |
| 19: N > C > O > L | Elastic net | 0.1444 | N: 0.1424 | C+N: 0.1408 | C+O+N: 0.1401 | C+O+L+N: 0.1402 |
| 19: N > C > O > L | Random forest | 0.1444 | N: 0.1432 | C+N: 0.1407 | C+O+N: 0.1403 | C+O+L+N: 0.1403 |
| 19: N > C > O > L | Boosting | 0.1444 | N: 0.1422 | C+N: 0.1411 | C+O+N: 0.1405 | C+O+L+N: 0.1397 |
| 20: N > C > L > O | Lasso (CV) | 0.1444 | N: 0.1423 | C+N: 0.1409 | C+L+N: 0.1403 | C+O+L+N: 0.1404 |
| 20: N > C > L > O | Relaxed lasso | 0.1444 | N: 0.1423 | C+N: 0.1409 | C+L+N: 0.1402 | C+O+L+N: 0.1405 |
| 20: N > C > L > O | Plug-in post-lasso | 0.1444 | N: 0.1428 | C+N: 0.1411 | C+L+N: 0.1403 | C+O+L+N: 0.1405 |
| 20: N > C > L > O | Elastic net | 0.1444 | N: 0.1424 | C+N: 0.1408 | C+L+N: 0.1399 | C+O+L+N: 0.1402 |
| 20: N > C > L > O | Random forest | 0.1444 | N: 0.1432 | C+N: 0.1407 | C+L+N: 0.1403 | C+O+L+N: 0.1403 |
| 20: N > C > L > O | Boosting | 0.1444 | N: 0.1422 | C+N: 0.1411 | C+L+N: 0.1408 | C+O+L+N: 0.1397 |
| 21: N > O > C > L | Lasso (CV) | 0.1444 | N: 0.1423 | O+N: 0.1418 | C+O+N: 0.1404 | C+O+L+N: 0.1404 |
| 21: N > O > C > L | Relaxed lasso | 0.1444 | N: 0.1423 | O+N: 0.1422 | C+O+N: 0.1404 | C+O+L+N: 0.1405 |
| 21: N > O > C > L | Plug-in post-lasso | 0.1444 | N: 0.1428 | O+N: 0.1426 | C+O+N: 0.1406 | C+O+L+N: 0.1405 |
| 21: N > O > C > L | Elastic net | 0.1444 | N: 0.1424 | O+N: 0.1417 | C+O+N: 0.1401 | C+O+L+N: 0.1402 |
| 21: N > O > C > L | Random forest | 0.1444 | N: 0.1432 | O+N: 0.1419 | C+O+N: 0.1403 | C+O+L+N: 0.1403 |
| 21: N > O > C > L | Boosting | 0.1444 | N: 0.1422 | O+N: 0.1419 | C+O+N: 0.1405 | C+O+L+N: 0.1397 |
| 22: N > O > L > C | Lasso (CV) | 0.1444 | N: 0.1423 | O+N: 0.1418 | O+L+N: 0.1422 | C+O+L+N: 0.1404 |
| 22: N > O > L > C | Relaxed lasso | 0.1444 | N: 0.1423 | O+N: 0.1422 | O+L+N: 0.1422 | C+O+L+N: 0.1405 |
| 22: N > O > L > C | Plug-in post-lasso | 0.1444 | N: 0.1428 | O+N: 0.1426 | O+L+N: 0.1420 | C+O+L+N: 0.1405 |
| 22: N > O > L > C | Elastic net | 0.1444 | N: 0.1424 | O+N: 0.1417 | O+L+N: 0.1419 | C+O+L+N: 0.1402 |
| 22: N > O > L > C | Random forest | 0.1444 | N: 0.1432 | O+N: 0.1419 | O+L+N: 0.1416 | C+O+L+N: 0.1403 |
| 22: N > O > L > C | Boosting | 0.1444 | N: 0.1422 | O+N: 0.1419 | O+L+N: 0.1419 | C+O+L+N: 0.1397 |
| 23: N > L > C > O | Lasso (CV) | 0.1444 | N: 0.1423 | L+N: 0.1420 | C+L+N: 0.1403 | C+O+L+N: 0.1404 |
| 23: N > L > C > O | Relaxed lasso | 0.1444 | N: 0.1423 | L+N: 0.1419 | C+L+N: 0.1402 | C+O+L+N: 0.1405 |
| 23: N > L > C > O | Plug-in post-lasso | 0.1444 | N: 0.1428 | L+N: 0.1418 | C+L+N: 0.1403 | C+O+L+N: 0.1405 |
| 23: N > L > C > O | Elastic net | 0.1444 | N: 0.1424 | L+N: 0.1418 | C+L+N: 0.1399 | C+O+L+N: 0.1402 |
| 23: N > L > C > O | Random forest | 0.1444 | N: 0.1432 | L+N: 0.1416 | C+L+N: 0.1403 | C+O+L+N: 0.1403 |
| 23: N > L > C > O | Boosting | 0.1444 | N: 0.1422 | L+N: 0.1418 | C+L+N: 0.1408 | C+O+L+N: 0.1397 |
| 24: N > L > O > C | Lasso (CV) | 0.1444 | N: 0.1423 | L+N: 0.1420 | O+L+N: 0.1422 | C+O+L+N: 0.1404 |
| 24: N > L > O > C | Relaxed lasso | 0.1444 | N: 0.1423 | L+N: 0.1419 | O+L+N: 0.1422 | C+O+L+N: 0.1405 |
| 24: N > L > O > C | Plug-in post-lasso | 0.1444 | N: 0.1428 | L+N: 0.1418 | O+L+N: 0.1420 | C+O+L+N: 0.1405 |
| 24: N > L > O > C | Elastic net | 0.1444 | N: 0.1424 | L+N: 0.1418 | O+L+N: 0.1419 | C+O+L+N: 0.1402 |
| 24: N > L > O > C | Random forest | 0.1444 | N: 0.1432 | L+N: 0.1416 | O+L+N: 0.1416 | C+O+L+N: 0.1403 |
| 24: N > L > O > C | Boosting | 0.1444 | N: 0.1422 | L+N: 0.1418 | O+L+N: 0.1419 | C+O+L+N: 0.1397 |
