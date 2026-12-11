# Why the API recommends chi-square or MAD depending on sample size

Both tests are always computed and both verdicts are returned. The field recommended_test says which one to read first: chi2 when n is below 1000, mad when n is 1000 or more. The value 1000 is a design choice of this project, based on its own simulation. It is not a value taken from the literature.

Simulation (scripts/simulate_thresholds.py): 20,000 samples per size drawn from an exact Benford distribution, so every rejection is a false alarm.

| n | mean MAD | MAD above 0.012 | MAD above 0.015 | chi-square p below 0.05 |
|---|---|---|---|---|
| 100 | 0.0235 | 97.8% | 91.5% | 4.9% |
| 250 | 0.0148 | 74.2% | 46.1% | 4.8% |
| 500 | 0.0105 | 29.3% | 7.1% | 5.0% |
| 1000 | 0.0074 | 2.3% | 0.1% | 5.1% |
| 2500 | 0.0047 | 0% | 0% | 5.0% |
| 5000 | 0.0033 | 0% | 0% | 5.0% |
| 10000 | 0.0023 | 0% | 0% | 4.8% |

Reading the table: the expected MAD falls with n, so a fixed threshold gives many false alarms in small samples (Cerqueti & Lupi, 2023, p. 684). The chi-square test keeps a false-alarm rate near 5% at every size, as also found by Hassler and Hosseinkouchack (2019, p. 1766). From about 1000 observations the 0.015 threshold gives almost no false alarms on exact Benford data.

Why MAD for larger samples: the sensitivity of the chi-square test grows with n. For perturbed Benford distributions whose MAD equals Nigrini's nonconformity threshold, the non-centrality parameter of the chi-square statistic is about 0.0238 times n for the first digit (Cerqueti & Lupi, 2023, p. 689), so a very large sample detects much smaller deviations than that. A rejection at a large n says less about the size of the deviation than a rejection at a small n (Cerqueti & Lupi, 2023, p. 679). MAD measures the size of the deviation, but its fixed thresholds have weak statistical foundations (Cerqueti & Lupi, 2023, p. 679), which is why the API returns both verdicts and the raw values.

Limits of this simulation: it measures only false alarms on exact Benford data and says nothing about how well each test detects real deviations. Detection power depends on the kind of deviation (Hassler & Hosseinkouchack, 2019, pp. 1767-1768).

## References

Cerqueti, R., & Lupi, C. (2023). Severe testing of Benford's law. TEST, 32, 677-694. https://doi.org/10.1007/s11749-023-00848-z

Hassler, U., & Hosseinkouchack, M. (2019). Testing the Newcomb-Benford law: Experimental evidence. Applied Economics Letters, 26(21), 1762-1769. https://doi.org/10.1080/13504851.2019.1597248
