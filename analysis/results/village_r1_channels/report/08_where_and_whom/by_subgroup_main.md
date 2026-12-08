Scores and calibration by subgroup, full set, main sample (3,800 surveyed non-leaders). Groups are descriptive; small groups are noisy.

| grouping | group | model | households | small group (n < 30) | actual take-up | mean predicted | Brier | base-rate Brier | AUC |
|---|---|---|---|---|---|---|---|---|---|
| caste | GENERAL | Lasso (CV) | 417 | False | 0.0839 | 0.1307 | 0.0795 | 0.0881 | 0.5535 |
| caste | MINORITY | Lasso (CV) | 115 | False | 0.3043 | 0.2093 | 0.2193 | 0.2247 | 0.5236 |
| caste | OBC | Lasso (CV) | 1930 | False | 0.1606 | 0.1787 | 0.1355 | 0.1356 | 0.5378 |
| caste | SC | Lasso (CV) | 1096 | False | 0.2600 | 0.2366 | 0.1951 | 0.1976 | 0.5244 |
| caste | ST | Lasso (CV) | 232 | False | 0.2328 | 0.1898 | 0.1809 | 0.1805 | 0.5239 |
| caste | UNKNOWN | Lasso (CV) | 10 | True | 0.2000 | 0.2236 | 0.1712 | 0.1591 | 0.1250 |
| religion | CHRISTIANITY | Lasso (CV) | 7 | True | 0.5714 | 0.2712 | 0.3921 | 0.3924 | 0.3333 |
| religion | HINDUISM | Lasso (CV) | 3608 | False | 0.1849 | 0.1911 | 0.1490 | 0.1508 | 0.5934 |
| religion | ISLAM | Lasso (CV) | 185 | False | 0.2703 | 0.2030 | 0.2009 | 0.2034 | 0.5330 |
| degree tercile (any tie) | 1 low | Lasso (CV) | 1267 | False | 0.1910 | 0.1936 | 0.1533 | 0.1544 | 0.5791 |
| degree tercile (any tie) | 2 middle | Lasso (CV) | 1266 | False | 0.1983 | 0.1898 | 0.1577 | 0.1591 | 0.5883 |
| degree tercile (any tie) | 3 high | Lasso (CV) | 1267 | False | 0.1800 | 0.1922 | 0.1448 | 0.1478 | 0.6108 |
| steps to nearest leader (any tie) | 1 | Lasso (CV) | 3287 | False | 0.1892 | 0.1905 | 0.1520 | 0.1535 | 0.5868 |
| steps to nearest leader (any tie) | 2 | Lasso (CV) | 508 | False | 0.1929 | 0.2004 | 0.1516 | 0.1557 | 0.6304 |
| steps to nearest leader (any tie) | 3plus | Lasso (CV) | 5 | True | 0.2000 | 0.2080 | 0.1754 | 0.1597 | 0.0000 |
| caste | GENERAL | Relaxed lasso | 417 | False | 0.0839 | 0.1246 | 0.0797 | 0.0881 | 0.5091 |
| caste | MINORITY | Relaxed lasso | 115 | False | 0.3043 | 0.2024 | 0.2211 | 0.2247 | 0.5146 |
| caste | OBC | Relaxed lasso | 1930 | False | 0.1606 | 0.1800 | 0.1357 | 0.1356 | 0.5387 |
| caste | SC | Relaxed lasso | 1096 | False | 0.2600 | 0.2374 | 0.1956 | 0.1976 | 0.5165 |
| caste | ST | Relaxed lasso | 232 | False | 0.2328 | 0.1926 | 0.1806 | 0.1805 | 0.5243 |
| caste | UNKNOWN | Relaxed lasso | 10 | True | 0.2000 | 0.2093 | 0.1659 | 0.1591 | 0.3125 |
| religion | CHRISTIANITY | Relaxed lasso | 7 | True | 0.5714 | 0.2586 | 0.4102 | 0.3924 | 0.3333 |
| religion | HINDUISM | Relaxed lasso | 3608 | False | 0.1849 | 0.1916 | 0.1492 | 0.1508 | 0.5891 |
| religion | ISLAM | Relaxed lasso | 185 | False | 0.2703 | 0.1971 | 0.2012 | 0.2034 | 0.5415 |
| degree tercile (any tie) | 1 low | Relaxed lasso | 1267 | False | 0.1910 | 0.1962 | 0.1534 | 0.1544 | 0.5782 |
| degree tercile (any tie) | 2 middle | Relaxed lasso | 1266 | False | 0.1983 | 0.1901 | 0.1582 | 0.1591 | 0.5805 |
| degree tercile (any tie) | 3 high | Relaxed lasso | 1267 | False | 0.1800 | 0.1897 | 0.1452 | 0.1478 | 0.6027 |
| steps to nearest leader (any tie) | 1 | Relaxed lasso | 3287 | False | 0.1892 | 0.1904 | 0.1523 | 0.1535 | 0.5815 |
| steps to nearest leader (any tie) | 2 | Relaxed lasso | 508 | False | 0.1929 | 0.2022 | 0.1519 | 0.1557 | 0.6269 |
| steps to nearest leader (any tie) | 3plus | Relaxed lasso | 5 | True | 0.2000 | 0.2162 | 0.1788 | 0.1597 | 0.2500 |
| caste | GENERAL | Plug-in post-lasso | 417 | False | 0.0839 | 0.0919 | 0.0793 | 0.0881 | 0.5476 |
| caste | MINORITY | Plug-in post-lasso | 115 | False | 0.3043 | 0.3025 | 0.2187 | 0.2247 | 0.4982 |
| caste | OBC | Plug-in post-lasso | 1930 | False | 0.1606 | 0.1695 | 0.1380 | 0.1356 | 0.5351 |
| caste | SC | Plug-in post-lasso | 1096 | False | 0.2600 | 0.2663 | 0.1985 | 0.1976 | 0.5222 |
| caste | ST | Plug-in post-lasso | 232 | False | 0.2328 | 0.1815 | 0.1850 | 0.1805 | 0.5220 |
| caste | UNKNOWN | Plug-in post-lasso | 10 | True | 0.2000 | 0.2809 | 0.1958 | 0.1591 | 0.1250 |
| religion | CHRISTIANITY | Plug-in post-lasso | 7 | True | 0.5714 | 0.3981 | 0.5148 | 0.3924 | 0.2500 |
| religion | HINDUISM | Plug-in post-lasso | 3608 | False | 0.1849 | 0.1898 | 0.1513 | 0.1508 | 0.5859 |
| religion | ISLAM | Plug-in post-lasso | 185 | False | 0.2703 | 0.2674 | 0.2026 | 0.2034 | 0.5156 |
| degree tercile (any tie) | 1 low | Plug-in post-lasso | 1267 | False | 0.1910 | 0.1930 | 0.1565 | 0.1544 | 0.5652 |
| degree tercile (any tie) | 2 middle | Plug-in post-lasso | 1266 | False | 0.1983 | 0.1898 | 0.1591 | 0.1591 | 0.5930 |
| degree tercile (any tie) | 3 high | Plug-in post-lasso | 1267 | False | 0.1800 | 0.1991 | 0.1478 | 0.1478 | 0.6043 |
| steps to nearest leader (any tie) | 1 | Plug-in post-lasso | 3287 | False | 0.1892 | 0.1924 | 0.1550 | 0.1535 | 0.5812 |
| steps to nearest leader (any tie) | 2 | Plug-in post-lasso | 508 | False | 0.1929 | 0.2034 | 0.1508 | 0.1557 | 0.6262 |
| steps to nearest leader (any tie) | 3plus | Plug-in post-lasso | 5 | True | 0.2000 | 0.2247 | 0.1781 | 0.1597 | 0.2500 |
| caste | GENERAL | Elastic net | 417 | False | 0.0839 | 0.1328 | 0.0785 | 0.0881 | 0.6205 |
| caste | MINORITY | Elastic net | 115 | False | 0.3043 | 0.2284 | 0.2164 | 0.2247 | 0.5439 |
| caste | OBC | Elastic net | 1930 | False | 0.1606 | 0.1756 | 0.1349 | 0.1356 | 0.5562 |
| caste | SC | Elastic net | 1096 | False | 0.2600 | 0.2353 | 0.1938 | 0.1976 | 0.5292 |
| caste | ST | Elastic net | 232 | False | 0.2328 | 0.1920 | 0.1793 | 0.1805 | 0.5676 |
| caste | UNKNOWN | Elastic net | 10 | True | 0.2000 | 0.2523 | 0.1744 | 0.1591 | 0.1875 |
| religion | CHRISTIANITY | Elastic net | 7 | True | 0.5714 | 0.3102 | 0.3689 | 0.3924 | 0.3333 |
| religion | HINDUISM | Elastic net | 3608 | False | 0.1849 | 0.1894 | 0.1480 | 0.1508 | 0.6048 |
| religion | ISLAM | Elastic net | 185 | False | 0.2703 | 0.2160 | 0.2000 | 0.2034 | 0.5333 |
| degree tercile (any tie) | 1 low | Elastic net | 1267 | False | 0.1910 | 0.1900 | 0.1523 | 0.1544 | 0.5904 |
| degree tercile (any tie) | 2 middle | Elastic net | 1266 | False | 0.1983 | 0.1893 | 0.1562 | 0.1591 | 0.6076 |
| degree tercile (any tie) | 3 high | Elastic net | 1267 | False | 0.1800 | 0.1935 | 0.1444 | 0.1478 | 0.6197 |
| steps to nearest leader (any tie) | 1 | Elastic net | 3287 | False | 0.1892 | 0.1899 | 0.1511 | 0.1535 | 0.5997 |
| steps to nearest leader (any tie) | 2 | Elastic net | 508 | False | 0.1929 | 0.1974 | 0.1500 | 0.1557 | 0.6497 |
| steps to nearest leader (any tie) | 3plus | Elastic net | 5 | True | 0.2000 | 0.1988 | 0.1790 | 0.1597 | 0.0000 |
| caste | GENERAL | Random forest | 417 | False | 0.0839 | 0.1576 | 0.0806 | 0.0881 | 0.6599 |
| caste | MINORITY | Random forest | 115 | False | 0.3043 | 0.1944 | 0.2226 | 0.2247 | 0.5325 |
| caste | OBC | Random forest | 1930 | False | 0.1606 | 0.1837 | 0.1349 | 0.1356 | 0.5562 |
| caste | SC | Random forest | 1096 | False | 0.2600 | 0.2315 | 0.1918 | 0.1976 | 0.5589 |
| caste | ST | Random forest | 232 | False | 0.2328 | 0.1972 | 0.1787 | 0.1805 | 0.5817 |
| caste | UNKNOWN | Random forest | 10 | True | 0.2000 | 0.1971 | 0.1502 | 0.1591 | 0.7500 |
| religion | CHRISTIANITY | Random forest | 7 | True | 0.5714 | 0.1969 | 0.3706 | 0.3924 | 0.7500 |
| religion | HINDUISM | Random forest | 3608 | False | 0.1849 | 0.1958 | 0.1477 | 0.1508 | 0.6039 |
| religion | ISLAM | Random forest | 185 | False | 0.2703 | 0.1961 | 0.2000 | 0.2034 | 0.5519 |
| degree tercile (any tie) | 1 low | Random forest | 1267 | False | 0.1910 | 0.1910 | 0.1524 | 0.1544 | 0.5816 |
| degree tercile (any tie) | 2 middle | Random forest | 1266 | False | 0.1983 | 0.1985 | 0.1557 | 0.1591 | 0.5957 |
| degree tercile (any tie) | 3 high | Random forest | 1267 | False | 0.1800 | 0.1979 | 0.1440 | 0.1478 | 0.6268 |
| steps to nearest leader (any tie) | 1 | Random forest | 3287 | False | 0.1892 | 0.1958 | 0.1506 | 0.1535 | 0.5968 |
| steps to nearest leader (any tie) | 2 | Random forest | 508 | False | 0.1929 | 0.1961 | 0.1513 | 0.1557 | 0.6333 |
| steps to nearest leader (any tie) | 3plus | Random forest | 5 | True | 0.2000 | 0.1818 | 0.1737 | 0.1597 | 0.2500 |
| caste | GENERAL | Boosting | 417 | False | 0.0839 | 0.1458 | 0.0810 | 0.0881 | 0.5542 |
| caste | MINORITY | Boosting | 115 | False | 0.3043 | 0.1973 | 0.2243 | 0.2247 | 0.5104 |
| caste | OBC | Boosting | 1930 | False | 0.1606 | 0.1812 | 0.1357 | 0.1356 | 0.5333 |
| caste | SC | Boosting | 1096 | False | 0.2600 | 0.2275 | 0.1964 | 0.1976 | 0.5214 |
| caste | ST | Boosting | 232 | False | 0.2328 | 0.1995 | 0.1797 | 0.1805 | 0.5619 |
| caste | UNKNOWN | Boosting | 10 | True | 0.2000 | 0.2061 | 0.1582 | 0.1591 | 0.5625 |
| religion | CHRISTIANITY | Boosting | 7 | True | 0.5714 | 0.2133 | 0.3815 | 0.3924 | 0.4167 |
| religion | HINDUISM | Boosting | 3608 | False | 0.1849 | 0.1920 | 0.1495 | 0.1508 | 0.5807 |
| religion | ISLAM | Boosting | 185 | False | 0.2703 | 0.1978 | 0.2043 | 0.2034 | 0.4992 |
| degree tercile (any tie) | 1 low | Boosting | 1267 | False | 0.1910 | 0.1882 | 0.1538 | 0.1544 | 0.5638 |
| degree tercile (any tie) | 2 middle | Boosting | 1266 | False | 0.1983 | 0.1947 | 0.1570 | 0.1591 | 0.5806 |
| degree tercile (any tie) | 3 high | Boosting | 1267 | False | 0.1800 | 0.1942 | 0.1472 | 0.1478 | 0.5869 |
| steps to nearest leader (any tie) | 1 | Boosting | 3287 | False | 0.1892 | 0.1920 | 0.1524 | 0.1535 | 0.5754 |
| steps to nearest leader (any tie) | 2 | Boosting | 508 | False | 0.1929 | 0.1948 | 0.1537 | 0.1557 | 0.5957 |
| steps to nearest leader (any tie) | 3plus | Boosting | 5 | True | 0.2000 | 0.1641 | 0.1800 | 0.1597 | 0.0000 |
