Pooled Brier after each step, for every order and model, main sample (3,800 surveyed non-leaders). Each step cell gives the feature set reached at that step and its Brier score.

| order | model | base rate | step 1 | step 2 | step 3 | step 4 |
|---|---|---|---|---|---|---|
| 01: C > O > L > N | Lasso (CV) | 0.1538 | C: 0.1509 | C+O: 0.1512 | C+O+L: 0.1516 | C+O+L+N: 0.1519 |
| 01: C > O > L > N | Relaxed lasso | 0.1538 | C: 0.1516 | C+O: 0.1522 | C+O+L: 0.1521 | C+O+L+N: 0.1522 |
| 01: C > O > L > N | Plug-in post-lasso | 0.1538 | C: 0.1512 | C+O: 0.1533 | C+O+L: 0.1536 | C+O+L+N: 0.1545 |
| 01: C > O > L > N | Elastic net | 0.1538 | C: 0.1509 | C+O: 0.1510 | C+O+L: 0.1512 | C+O+L+N: 0.1510 |
| 01: C > O > L > N | Random forest | 0.1538 | C: 0.1509 | C+O: 0.1517 | C+O+L: 0.1512 | C+O+L+N: 0.1507 |
| 01: C > O > L > N | Boosting | 0.1538 | C: 0.1507 | C+O: 0.1523 | C+O+L: 0.1519 | C+O+L+N: 0.1526 |
| 02: C > O > N > L | Lasso (CV) | 0.1538 | C: 0.1509 | C+O: 0.1512 | C+O+N: 0.1518 | C+O+L+N: 0.1519 |
| 02: C > O > N > L | Relaxed lasso | 0.1538 | C: 0.1516 | C+O: 0.1522 | C+O+N: 0.1523 | C+O+L+N: 0.1522 |
| 02: C > O > N > L | Plug-in post-lasso | 0.1538 | C: 0.1512 | C+O: 0.1533 | C+O+N: 0.1543 | C+O+L+N: 0.1545 |
| 02: C > O > N > L | Elastic net | 0.1538 | C: 0.1509 | C+O: 0.1510 | C+O+N: 0.1510 | C+O+L+N: 0.1510 |
| 02: C > O > N > L | Random forest | 0.1538 | C: 0.1509 | C+O: 0.1517 | C+O+N: 0.1506 | C+O+L+N: 0.1507 |
| 02: C > O > N > L | Boosting | 0.1538 | C: 0.1507 | C+O: 0.1523 | C+O+N: 0.1521 | C+O+L+N: 0.1526 |
| 03: C > L > O > N | Lasso (CV) | 0.1538 | C: 0.1509 | C+L: 0.1512 | C+O+L: 0.1516 | C+O+L+N: 0.1519 |
| 03: C > L > O > N | Relaxed lasso | 0.1538 | C: 0.1516 | C+L: 0.1520 | C+O+L: 0.1521 | C+O+L+N: 0.1522 |
| 03: C > L > O > N | Plug-in post-lasso | 0.1538 | C: 0.1512 | C+L: 0.1519 | C+O+L: 0.1536 | C+O+L+N: 0.1545 |
| 03: C > L > O > N | Elastic net | 0.1538 | C: 0.1509 | C+L: 0.1511 | C+O+L: 0.1512 | C+O+L+N: 0.1510 |
| 03: C > L > O > N | Random forest | 0.1538 | C: 0.1509 | C+L: 0.1520 | C+O+L: 0.1512 | C+O+L+N: 0.1507 |
| 03: C > L > O > N | Boosting | 0.1538 | C: 0.1507 | C+L: 0.1521 | C+O+L: 0.1519 | C+O+L+N: 0.1526 |
| 04: C > L > N > O | Lasso (CV) | 0.1538 | C: 0.1509 | C+L: 0.1512 | C+L+N: 0.1514 | C+O+L+N: 0.1519 |
| 04: C > L > N > O | Relaxed lasso | 0.1538 | C: 0.1516 | C+L: 0.1520 | C+L+N: 0.1517 | C+O+L+N: 0.1522 |
| 04: C > L > N > O | Plug-in post-lasso | 0.1538 | C: 0.1512 | C+L: 0.1519 | C+L+N: 0.1526 | C+O+L+N: 0.1545 |
| 04: C > L > N > O | Elastic net | 0.1538 | C: 0.1509 | C+L: 0.1511 | C+L+N: 0.1512 | C+O+L+N: 0.1510 |
| 04: C > L > N > O | Random forest | 0.1538 | C: 0.1509 | C+L: 0.1520 | C+L+N: 0.1507 | C+O+L+N: 0.1507 |
| 04: C > L > N > O | Boosting | 0.1538 | C: 0.1507 | C+L: 0.1521 | C+L+N: 0.1524 | C+O+L+N: 0.1526 |
| 05: C > N > O > L | Lasso (CV) | 0.1538 | C: 0.1509 | C+N: 0.1512 | C+O+N: 0.1518 | C+O+L+N: 0.1519 |
| 05: C > N > O > L | Relaxed lasso | 0.1538 | C: 0.1516 | C+N: 0.1516 | C+O+N: 0.1523 | C+O+L+N: 0.1522 |
| 05: C > N > O > L | Plug-in post-lasso | 0.1538 | C: 0.1512 | C+N: 0.1517 | C+O+N: 0.1543 | C+O+L+N: 0.1545 |
| 05: C > N > O > L | Elastic net | 0.1538 | C: 0.1509 | C+N: 0.1510 | C+O+N: 0.1510 | C+O+L+N: 0.1510 |
| 05: C > N > O > L | Random forest | 0.1538 | C: 0.1509 | C+N: 0.1510 | C+O+N: 0.1506 | C+O+L+N: 0.1507 |
| 05: C > N > O > L | Boosting | 0.1538 | C: 0.1507 | C+N: 0.1517 | C+O+N: 0.1521 | C+O+L+N: 0.1526 |
| 06: C > N > L > O | Lasso (CV) | 0.1538 | C: 0.1509 | C+N: 0.1512 | C+L+N: 0.1514 | C+O+L+N: 0.1519 |
| 06: C > N > L > O | Relaxed lasso | 0.1538 | C: 0.1516 | C+N: 0.1516 | C+L+N: 0.1517 | C+O+L+N: 0.1522 |
| 06: C > N > L > O | Plug-in post-lasso | 0.1538 | C: 0.1512 | C+N: 0.1517 | C+L+N: 0.1526 | C+O+L+N: 0.1545 |
| 06: C > N > L > O | Elastic net | 0.1538 | C: 0.1509 | C+N: 0.1510 | C+L+N: 0.1512 | C+O+L+N: 0.1510 |
| 06: C > N > L > O | Random forest | 0.1538 | C: 0.1509 | C+N: 0.1510 | C+L+N: 0.1507 | C+O+L+N: 0.1507 |
| 06: C > N > L > O | Boosting | 0.1538 | C: 0.1507 | C+N: 0.1517 | C+L+N: 0.1524 | C+O+L+N: 0.1526 |
| 07: O > C > L > N | Lasso (CV) | 0.1538 | O: 0.1542 | C+O: 0.1512 | C+O+L: 0.1516 | C+O+L+N: 0.1519 |
| 07: O > C > L > N | Relaxed lasso | 0.1538 | O: 0.1544 | C+O: 0.1522 | C+O+L: 0.1521 | C+O+L+N: 0.1522 |
| 07: O > C > L > N | Plug-in post-lasso | 0.1538 | O: 0.1560 | C+O: 0.1533 | C+O+L: 0.1536 | C+O+L+N: 0.1545 |
| 07: O > C > L > N | Elastic net | 0.1538 | O: 0.1541 | C+O: 0.1510 | C+O+L: 0.1512 | C+O+L+N: 0.1510 |
| 07: O > C > L > N | Random forest | 0.1538 | O: 0.1534 | C+O: 0.1517 | C+O+L: 0.1512 | C+O+L+N: 0.1507 |
| 07: O > C > L > N | Boosting | 0.1538 | O: 0.1532 | C+O: 0.1523 | C+O+L: 0.1519 | C+O+L+N: 0.1526 |
| 08: O > C > N > L | Lasso (CV) | 0.1538 | O: 0.1542 | C+O: 0.1512 | C+O+N: 0.1518 | C+O+L+N: 0.1519 |
| 08: O > C > N > L | Relaxed lasso | 0.1538 | O: 0.1544 | C+O: 0.1522 | C+O+N: 0.1523 | C+O+L+N: 0.1522 |
| 08: O > C > N > L | Plug-in post-lasso | 0.1538 | O: 0.1560 | C+O: 0.1533 | C+O+N: 0.1543 | C+O+L+N: 0.1545 |
| 08: O > C > N > L | Elastic net | 0.1538 | O: 0.1541 | C+O: 0.1510 | C+O+N: 0.1510 | C+O+L+N: 0.1510 |
| 08: O > C > N > L | Random forest | 0.1538 | O: 0.1534 | C+O: 0.1517 | C+O+N: 0.1506 | C+O+L+N: 0.1507 |
| 08: O > C > N > L | Boosting | 0.1538 | O: 0.1532 | C+O: 0.1523 | C+O+N: 0.1521 | C+O+L+N: 0.1526 |
| 09: O > L > C > N | Lasso (CV) | 0.1538 | O: 0.1542 | O+L: 0.1539 | C+O+L: 0.1516 | C+O+L+N: 0.1519 |
| 09: O > L > C > N | Relaxed lasso | 0.1538 | O: 0.1544 | O+L: 0.1540 | C+O+L: 0.1521 | C+O+L+N: 0.1522 |
| 09: O > L > C > N | Plug-in post-lasso | 0.1538 | O: 0.1560 | O+L: 0.1561 | C+O+L: 0.1536 | C+O+L+N: 0.1545 |
| 09: O > L > C > N | Elastic net | 0.1538 | O: 0.1541 | O+L: 0.1539 | C+O+L: 0.1512 | C+O+L+N: 0.1510 |
| 09: O > L > C > N | Random forest | 0.1538 | O: 0.1534 | O+L: 0.1533 | C+O+L: 0.1512 | C+O+L+N: 0.1507 |
| 09: O > L > C > N | Boosting | 0.1538 | O: 0.1532 | O+L: 0.1539 | C+O+L: 0.1519 | C+O+L+N: 0.1526 |
| 10: O > L > N > C | Lasso (CV) | 0.1538 | O: 0.1542 | O+L: 0.1539 | O+L+N: 0.1522 | C+O+L+N: 0.1519 |
| 10: O > L > N > C | Relaxed lasso | 0.1538 | O: 0.1544 | O+L: 0.1540 | O+L+N: 0.1528 | C+O+L+N: 0.1522 |
| 10: O > L > N > C | Plug-in post-lasso | 0.1538 | O: 0.1560 | O+L: 0.1561 | O+L+N: 0.1539 | C+O+L+N: 0.1545 |
| 10: O > L > N > C | Elastic net | 0.1538 | O: 0.1541 | O+L: 0.1539 | O+L+N: 0.1516 | C+O+L+N: 0.1510 |
| 10: O > L > N > C | Random forest | 0.1538 | O: 0.1534 | O+L: 0.1533 | O+L+N: 0.1506 | C+O+L+N: 0.1507 |
| 10: O > L > N > C | Boosting | 0.1538 | O: 0.1532 | O+L: 0.1539 | O+L+N: 0.1518 | C+O+L+N: 0.1526 |
| 11: O > N > C > L | Lasso (CV) | 0.1538 | O: 0.1542 | O+N: 0.1520 | C+O+N: 0.1518 | C+O+L+N: 0.1519 |
| 11: O > N > C > L | Relaxed lasso | 0.1538 | O: 0.1544 | O+N: 0.1521 | C+O+N: 0.1523 | C+O+L+N: 0.1522 |
| 11: O > N > C > L | Plug-in post-lasso | 0.1538 | O: 0.1560 | O+N: 0.1533 | C+O+N: 0.1543 | C+O+L+N: 0.1545 |
| 11: O > N > C > L | Elastic net | 0.1538 | O: 0.1541 | O+N: 0.1516 | C+O+N: 0.1510 | C+O+L+N: 0.1510 |
| 11: O > N > C > L | Random forest | 0.1538 | O: 0.1534 | O+N: 0.1515 | C+O+N: 0.1506 | C+O+L+N: 0.1507 |
| 11: O > N > C > L | Boosting | 0.1538 | O: 0.1532 | O+N: 0.1525 | C+O+N: 0.1521 | C+O+L+N: 0.1526 |
| 12: O > N > L > C | Lasso (CV) | 0.1538 | O: 0.1542 | O+N: 0.1520 | O+L+N: 0.1522 | C+O+L+N: 0.1519 |
| 12: O > N > L > C | Relaxed lasso | 0.1538 | O: 0.1544 | O+N: 0.1521 | O+L+N: 0.1528 | C+O+L+N: 0.1522 |
| 12: O > N > L > C | Plug-in post-lasso | 0.1538 | O: 0.1560 | O+N: 0.1533 | O+L+N: 0.1539 | C+O+L+N: 0.1545 |
| 12: O > N > L > C | Elastic net | 0.1538 | O: 0.1541 | O+N: 0.1516 | O+L+N: 0.1516 | C+O+L+N: 0.1510 |
| 12: O > N > L > C | Random forest | 0.1538 | O: 0.1534 | O+N: 0.1515 | O+L+N: 0.1506 | C+O+L+N: 0.1507 |
| 12: O > N > L > C | Boosting | 0.1538 | O: 0.1532 | O+N: 0.1525 | O+L+N: 0.1518 | C+O+L+N: 0.1526 |
| 13: L > C > O > N | Lasso (CV) | 0.1538 | L: 0.1538 | C+L: 0.1512 | C+O+L: 0.1516 | C+O+L+N: 0.1519 |
| 13: L > C > O > N | Relaxed lasso | 0.1538 | L: 0.1539 | C+L: 0.1520 | C+O+L: 0.1521 | C+O+L+N: 0.1522 |
| 13: L > C > O > N | Plug-in post-lasso | 0.1538 | L: 0.1543 | C+L: 0.1519 | C+O+L: 0.1536 | C+O+L+N: 0.1545 |
| 13: L > C > O > N | Elastic net | 0.1538 | L: 0.1539 | C+L: 0.1511 | C+O+L: 0.1512 | C+O+L+N: 0.1510 |
| 13: L > C > O > N | Random forest | 0.1538 | L: 0.1544 | C+L: 0.1520 | C+O+L: 0.1512 | C+O+L+N: 0.1507 |
| 13: L > C > O > N | Boosting | 0.1538 | L: 0.1542 | C+L: 0.1521 | C+O+L: 0.1519 | C+O+L+N: 0.1526 |
| 14: L > C > N > O | Lasso (CV) | 0.1538 | L: 0.1538 | C+L: 0.1512 | C+L+N: 0.1514 | C+O+L+N: 0.1519 |
| 14: L > C > N > O | Relaxed lasso | 0.1538 | L: 0.1539 | C+L: 0.1520 | C+L+N: 0.1517 | C+O+L+N: 0.1522 |
| 14: L > C > N > O | Plug-in post-lasso | 0.1538 | L: 0.1543 | C+L: 0.1519 | C+L+N: 0.1526 | C+O+L+N: 0.1545 |
| 14: L > C > N > O | Elastic net | 0.1538 | L: 0.1539 | C+L: 0.1511 | C+L+N: 0.1512 | C+O+L+N: 0.1510 |
| 14: L > C > N > O | Random forest | 0.1538 | L: 0.1544 | C+L: 0.1520 | C+L+N: 0.1507 | C+O+L+N: 0.1507 |
| 14: L > C > N > O | Boosting | 0.1538 | L: 0.1542 | C+L: 0.1521 | C+L+N: 0.1524 | C+O+L+N: 0.1526 |
| 15: L > O > C > N | Lasso (CV) | 0.1538 | L: 0.1538 | O+L: 0.1539 | C+O+L: 0.1516 | C+O+L+N: 0.1519 |
| 15: L > O > C > N | Relaxed lasso | 0.1538 | L: 0.1539 | O+L: 0.1540 | C+O+L: 0.1521 | C+O+L+N: 0.1522 |
| 15: L > O > C > N | Plug-in post-lasso | 0.1538 | L: 0.1543 | O+L: 0.1561 | C+O+L: 0.1536 | C+O+L+N: 0.1545 |
| 15: L > O > C > N | Elastic net | 0.1538 | L: 0.1539 | O+L: 0.1539 | C+O+L: 0.1512 | C+O+L+N: 0.1510 |
| 15: L > O > C > N | Random forest | 0.1538 | L: 0.1544 | O+L: 0.1533 | C+O+L: 0.1512 | C+O+L+N: 0.1507 |
| 15: L > O > C > N | Boosting | 0.1538 | L: 0.1542 | O+L: 0.1539 | C+O+L: 0.1519 | C+O+L+N: 0.1526 |
| 16: L > O > N > C | Lasso (CV) | 0.1538 | L: 0.1538 | O+L: 0.1539 | O+L+N: 0.1522 | C+O+L+N: 0.1519 |
| 16: L > O > N > C | Relaxed lasso | 0.1538 | L: 0.1539 | O+L: 0.1540 | O+L+N: 0.1528 | C+O+L+N: 0.1522 |
| 16: L > O > N > C | Plug-in post-lasso | 0.1538 | L: 0.1543 | O+L: 0.1561 | O+L+N: 0.1539 | C+O+L+N: 0.1545 |
| 16: L > O > N > C | Elastic net | 0.1538 | L: 0.1539 | O+L: 0.1539 | O+L+N: 0.1516 | C+O+L+N: 0.1510 |
| 16: L > O > N > C | Random forest | 0.1538 | L: 0.1544 | O+L: 0.1533 | O+L+N: 0.1506 | C+O+L+N: 0.1507 |
| 16: L > O > N > C | Boosting | 0.1538 | L: 0.1542 | O+L: 0.1539 | O+L+N: 0.1518 | C+O+L+N: 0.1526 |
| 17: L > N > C > O | Lasso (CV) | 0.1538 | L: 0.1538 | L+N: 0.1518 | C+L+N: 0.1514 | C+O+L+N: 0.1519 |
| 17: L > N > C > O | Relaxed lasso | 0.1538 | L: 0.1539 | L+N: 0.1522 | C+L+N: 0.1517 | C+O+L+N: 0.1522 |
| 17: L > N > C > O | Plug-in post-lasso | 0.1538 | L: 0.1543 | L+N: 0.1524 | C+L+N: 0.1526 | C+O+L+N: 0.1545 |
| 17: L > N > C > O | Elastic net | 0.1538 | L: 0.1539 | L+N: 0.1514 | C+L+N: 0.1512 | C+O+L+N: 0.1510 |
| 17: L > N > C > O | Random forest | 0.1538 | L: 0.1544 | L+N: 0.1517 | C+L+N: 0.1507 | C+O+L+N: 0.1507 |
| 17: L > N > C > O | Boosting | 0.1538 | L: 0.1542 | L+N: 0.1535 | C+L+N: 0.1524 | C+O+L+N: 0.1526 |
| 18: L > N > O > C | Lasso (CV) | 0.1538 | L: 0.1538 | L+N: 0.1518 | O+L+N: 0.1522 | C+O+L+N: 0.1519 |
| 18: L > N > O > C | Relaxed lasso | 0.1538 | L: 0.1539 | L+N: 0.1522 | O+L+N: 0.1528 | C+O+L+N: 0.1522 |
| 18: L > N > O > C | Plug-in post-lasso | 0.1538 | L: 0.1543 | L+N: 0.1524 | O+L+N: 0.1539 | C+O+L+N: 0.1545 |
| 18: L > N > O > C | Elastic net | 0.1538 | L: 0.1539 | L+N: 0.1514 | O+L+N: 0.1516 | C+O+L+N: 0.1510 |
| 18: L > N > O > C | Random forest | 0.1538 | L: 0.1544 | L+N: 0.1517 | O+L+N: 0.1506 | C+O+L+N: 0.1507 |
| 18: L > N > O > C | Boosting | 0.1538 | L: 0.1542 | L+N: 0.1535 | O+L+N: 0.1518 | C+O+L+N: 0.1526 |
| 19: N > C > O > L | Lasso (CV) | 0.1538 | N: 0.1515 | C+N: 0.1512 | C+O+N: 0.1518 | C+O+L+N: 0.1519 |
| 19: N > C > O > L | Relaxed lasso | 0.1538 | N: 0.1521 | C+N: 0.1516 | C+O+N: 0.1523 | C+O+L+N: 0.1522 |
| 19: N > C > O > L | Plug-in post-lasso | 0.1538 | N: 0.1516 | C+N: 0.1517 | C+O+N: 0.1543 | C+O+L+N: 0.1545 |
| 19: N > C > O > L | Elastic net | 0.1538 | N: 0.1512 | C+N: 0.1510 | C+O+N: 0.1510 | C+O+L+N: 0.1510 |
| 19: N > C > O > L | Random forest | 0.1538 | N: 0.1530 | C+N: 0.1510 | C+O+N: 0.1506 | C+O+L+N: 0.1507 |
| 19: N > C > O > L | Boosting | 0.1538 | N: 0.1527 | C+N: 0.1517 | C+O+N: 0.1521 | C+O+L+N: 0.1526 |
| 20: N > C > L > O | Lasso (CV) | 0.1538 | N: 0.1515 | C+N: 0.1512 | C+L+N: 0.1514 | C+O+L+N: 0.1519 |
| 20: N > C > L > O | Relaxed lasso | 0.1538 | N: 0.1521 | C+N: 0.1516 | C+L+N: 0.1517 | C+O+L+N: 0.1522 |
| 20: N > C > L > O | Plug-in post-lasso | 0.1538 | N: 0.1516 | C+N: 0.1517 | C+L+N: 0.1526 | C+O+L+N: 0.1545 |
| 20: N > C > L > O | Elastic net | 0.1538 | N: 0.1512 | C+N: 0.1510 | C+L+N: 0.1512 | C+O+L+N: 0.1510 |
| 20: N > C > L > O | Random forest | 0.1538 | N: 0.1530 | C+N: 0.1510 | C+L+N: 0.1507 | C+O+L+N: 0.1507 |
| 20: N > C > L > O | Boosting | 0.1538 | N: 0.1527 | C+N: 0.1517 | C+L+N: 0.1524 | C+O+L+N: 0.1526 |
| 21: N > O > C > L | Lasso (CV) | 0.1538 | N: 0.1515 | O+N: 0.1520 | C+O+N: 0.1518 | C+O+L+N: 0.1519 |
| 21: N > O > C > L | Relaxed lasso | 0.1538 | N: 0.1521 | O+N: 0.1521 | C+O+N: 0.1523 | C+O+L+N: 0.1522 |
| 21: N > O > C > L | Plug-in post-lasso | 0.1538 | N: 0.1516 | O+N: 0.1533 | C+O+N: 0.1543 | C+O+L+N: 0.1545 |
| 21: N > O > C > L | Elastic net | 0.1538 | N: 0.1512 | O+N: 0.1516 | C+O+N: 0.1510 | C+O+L+N: 0.1510 |
| 21: N > O > C > L | Random forest | 0.1538 | N: 0.1530 | O+N: 0.1515 | C+O+N: 0.1506 | C+O+L+N: 0.1507 |
| 21: N > O > C > L | Boosting | 0.1538 | N: 0.1527 | O+N: 0.1525 | C+O+N: 0.1521 | C+O+L+N: 0.1526 |
| 22: N > O > L > C | Lasso (CV) | 0.1538 | N: 0.1515 | O+N: 0.1520 | O+L+N: 0.1522 | C+O+L+N: 0.1519 |
| 22: N > O > L > C | Relaxed lasso | 0.1538 | N: 0.1521 | O+N: 0.1521 | O+L+N: 0.1528 | C+O+L+N: 0.1522 |
| 22: N > O > L > C | Plug-in post-lasso | 0.1538 | N: 0.1516 | O+N: 0.1533 | O+L+N: 0.1539 | C+O+L+N: 0.1545 |
| 22: N > O > L > C | Elastic net | 0.1538 | N: 0.1512 | O+N: 0.1516 | O+L+N: 0.1516 | C+O+L+N: 0.1510 |
| 22: N > O > L > C | Random forest | 0.1538 | N: 0.1530 | O+N: 0.1515 | O+L+N: 0.1506 | C+O+L+N: 0.1507 |
| 22: N > O > L > C | Boosting | 0.1538 | N: 0.1527 | O+N: 0.1525 | O+L+N: 0.1518 | C+O+L+N: 0.1526 |
| 23: N > L > C > O | Lasso (CV) | 0.1538 | N: 0.1515 | L+N: 0.1518 | C+L+N: 0.1514 | C+O+L+N: 0.1519 |
| 23: N > L > C > O | Relaxed lasso | 0.1538 | N: 0.1521 | L+N: 0.1522 | C+L+N: 0.1517 | C+O+L+N: 0.1522 |
| 23: N > L > C > O | Plug-in post-lasso | 0.1538 | N: 0.1516 | L+N: 0.1524 | C+L+N: 0.1526 | C+O+L+N: 0.1545 |
| 23: N > L > C > O | Elastic net | 0.1538 | N: 0.1512 | L+N: 0.1514 | C+L+N: 0.1512 | C+O+L+N: 0.1510 |
| 23: N > L > C > O | Random forest | 0.1538 | N: 0.1530 | L+N: 0.1517 | C+L+N: 0.1507 | C+O+L+N: 0.1507 |
| 23: N > L > C > O | Boosting | 0.1538 | N: 0.1527 | L+N: 0.1535 | C+L+N: 0.1524 | C+O+L+N: 0.1526 |
| 24: N > L > O > C | Lasso (CV) | 0.1538 | N: 0.1515 | L+N: 0.1518 | O+L+N: 0.1522 | C+O+L+N: 0.1519 |
| 24: N > L > O > C | Relaxed lasso | 0.1538 | N: 0.1521 | L+N: 0.1522 | O+L+N: 0.1528 | C+O+L+N: 0.1522 |
| 24: N > L > O > C | Plug-in post-lasso | 0.1538 | N: 0.1516 | L+N: 0.1524 | O+L+N: 0.1539 | C+O+L+N: 0.1545 |
| 24: N > L > O > C | Elastic net | 0.1538 | N: 0.1512 | L+N: 0.1514 | O+L+N: 0.1516 | C+O+L+N: 0.1510 |
| 24: N > L > O > C | Random forest | 0.1538 | N: 0.1530 | L+N: 0.1517 | O+L+N: 0.1506 | C+O+L+N: 0.1507 |
| 24: N > L > O > C | Boosting | 0.1538 | N: 0.1527 | L+N: 0.1535 | O+L+N: 0.1518 | C+O+L+N: 0.1526 |
