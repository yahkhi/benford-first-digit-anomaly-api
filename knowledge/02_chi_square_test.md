# Chi-square test for the first digit

Pearson's chi-square statistic compares the observed first-digit proportions with Benford's probabilities, Q = n * sum((p_i - b_i)^2 / b_i). Under conformity it follows a chi-square distribution with k - 1 degrees of freedom, which is 8 for the nine first digits (Cerqueti & Lupi, 2023, pp. 684-685, Eq. 15).

When the data follow Benford's law exactly, the test at the 5% level rejects in about 5% of samples: 5.33% (n = 100), 5.28% (n = 200), 4.90% (n = 500) and 5.31% (n = 1000) in a simulation by Hassler and Hosseinkouchack (2019, p. 1766, Table 1). This project's own simulation gives 4.8% to 5.1% for n between 100 and 1000.

Large samples: with very many observations the chi-square p-value tends to be small, because real data almost never match a theoretical distribution exactly (Berkson, 1938, pp. 526-527). In Benford testing this is called the "excess power" or "large n" problem: the test can reject even when the deviation is tiny and practically unimportant (Cerqueti & Lupi, 2023, p. 678). Cerqueti and Lupi (2023, p. 679) note that this is a property of any consistent test. The difficulty is that a rejection at a very large n says less about how large the deviation is than a rejection at a small n. A small p-value therefore shows that a deviation is detectable, not that it is large.

Power depends on the kind of deviation. When all digits depart gradually from Benford's law, the chi-square test had the lowest power among the tests compared by Hassler and Hosseinkouchack, but it ranked second when a share of ones was turned into nines (2019, pp. 1767-1768). The authors recommend a one-sided mean test instead; this API does not implement it.

Minimum sample: Cerqueti and Lupi (2023, p. 688) set the minimum for the first digit at 110 observations, so that every digit has an expected count of at least 5. This API uses the same minimum.

The 5% level is a conventional significance level (Cowles & Davis, 1982). In the Benford literature it is the standard reference point: Hassler and Hosseinkouchack (2019, p. 1766, Table 1) report the size of tests of Benford's law at the nominal 5% level, and Fewster (2009, p. 31) counts a chi-squared test as failed when its p-value is 0.05 or less. The choice is a convention rather than a result: Berkson (1938, p. 530) already called P = 0.05 an arbitrary limit. In this API alpha = 0.05 is a setting (`chi2_alpha`), not a result derived from data.

## References

Berkson, J. (1938). Some difficulties of interpretation encountered in the application of the chi-square test. Journal of the American Statistical Association, 33(203), 526-536. https://doi.org/10.1080/01621459.1938.10502329

Cerqueti, R., & Lupi, C. (2023). Severe testing of Benford's law. TEST, 32, 677-694. https://doi.org/10.1007/s11749-023-00848-z

Cowles, M., & Davis, C. (1982). On the origins of the .05 level of statistical significance. American Psychologist, 37(5), 553-558. https://doi.org/10.1037/0003-066X.37.5.553

Hassler, U., & Hosseinkouchack, M. (2019). Testing the Newcomb-Benford law: Experimental evidence. Applied Economics Letters, 26(21), 1762-1769. https://doi.org/10.1080/13504851.2019.1597248

Fewster, R. M. (2009). A simple explanation of Benford's law. The American Statistician, 63(1), 26-32. https://doi.org/10.1198/tast.2009.0005
