# Why the API recommends chi-square or MAD depending on sample size

Both tests are always computed and both verdicts are returned. The field `recommended_test` says which test to read first: the chi-square test for samples with fewer than 1000 observations and the MAD test for samples with 1000 or more. The cutoff of 1000 observations is a design choice of this project, based on its own Monte Carlo simulation. It is not a value taken from the literature.

Monte Carlo simulation (scripts/simulate_thresholds.py): 20,000 samples per size drawn from an exact Benford distribution, so every rejection is a false alarm.

| n | mean MAD | MAD above 0.015 | chi-square p below 0.05 |
|---|---|---|---|
| 100 | 0.0235 | 91.5% | 4.9% |
| 250 | 0.0148 | 46.1% | 4.8% |
| 500 | 0.0105 | 7.1% | 5.0% |
| 1000 | 0.0074 | 0.1% | 5.1% |
| 2500 | 0.0047 | 0% | 5.0% |
| 5000 | 0.0033 | 0% | 5.0% |
| 10000 | 0.0023 | 0% | 4.8% |

Why chi-square for smaller samples: in the Monte Carlo simulation, the chi-square test keeps a false-alarm rate near 5% at every sample size, as Hassler and Hosseinkouchack (2019, p. 1766, Table 1) also found for n between 100 and 1000. In contrast, the expected MAD falls with n, so a fixed MAD threshold gives many false alarms in small samples (Cerqueti & Lupi, 2023, p. 684). In the simulation, the 0.015 threshold flags 91.5% of exact Benford samples at n = 100 and 7.1% at n = 500.

Why MAD for larger samples: in a large enough sample the 0.015 threshold gives almost no false alarms on exact Benford data. In the Monte Carlo simulation, the 0.015 threshold flags 0.1% of exact Benford samples at n = 1000 and none from n = 2500. The chi-square test is less suitable for large samples: with very many observations, given that a deviation from Benford's law is present, the p-value of the chi-square test tends to be small, i.e. the test tends to report nonconformity, even when the deviation is practically unimportant (Berkson, 1938, pp. 526-527; Cerqueti & Lupi, 2023, p. 678). For n of 1000 or more the API therefore recommends MAD.

If at a small n the MAD test reports nonconformity while the chi-square test reports conformity, the MAD verdict may reflect the sample size rather than a real deviation (Cerqueti & Lupi, 2023, p. 684).

## References

Berkson, J. (1938). Some difficulties of interpretation encountered in the application of the chi-square test. Journal of the American Statistical Association, 33(203), 526-536. https://doi.org/10.1080/01621459.1938.10502329

Cerqueti, R., & Lupi, C. (2023). Severe testing of Benford's law. TEST, 32, 677-694. https://doi.org/10.1007/s11749-023-00848-z

Hassler, U., & Hosseinkouchack, M. (2019). Testing the Newcomb-Benford law: Experimental evidence. Applied Economics Letters, 26(21), 1762-1769. https://doi.org/10.1080/13504851.2019.1597248
