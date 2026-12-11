# Chi-square test for the first digit

Pearson's chi-square statistic compares the observed first-digit proportions with Benford's probabilities, Q = n * sum((p_i - b_i)^2 / b_i). Under conformity it follows a chi-square distribution with k - 1 degrees of freedom, which is 8 for the nine first digits (Cerqueti & Lupi, 2023, pp. 684-685, Eq. 15).

When the data follow Benford's law exactly, the test at the 5% level rejects in about 5% of samples: 5.33% (n = 100), 5.28% (n = 200), 4.90% (n = 500) and 5.31% (n = 1000) in a simulation by Hassler and Hosseinkouchack (2019, p. 1766, Table 1). This project's own simulation gives 4.8% to 5.1% for n between 100 and 1000.

Large samples: with very many observations the chi-square p-value tends to be small, because real data almost never match a theoretical distribution exactly (Berkson, 1938, pp. 526-527). In Benford testing this is called the "excess power" or "large n" problem: the test can reject even when the deviation is tiny and practically unimportant (Cerqueti & Lupi, 2023, p. 678). Cerqueti and Lupi (2023, p. 679) note that this is a property of any consistent test. The difficulty is that a rejection at a very large n says less about how large the deviation is than a rejection at a small n. A small p-value therefore shows that a deviation is detectable, not that it is large.

Power depends on the kind of deviation. When all digits depart gradually from Benford's law, the chi-square test had the lowest power among the tests compared by Hassler and Hosseinkouchack, but it ranked second when a share of ones was turned into nines (2019, pp. 1767-1768). The authors recommend a one-sided mean test instead; this API does not implement it.

Minimum sample: Cerqueti and Lupi (2023, p. 688) set the minimum for the first digit at 110 observations, so that every digit has an expected count of at least 5. This API uses the same minimum.

## References

Berkson, J. (1938). Some difficulties of interpretation encountered in the application of the chi-square test. Journal of the American Statistical Association, 33(203), 526-536. https://doi.org/10.1080/01621459.1938.10502329

Cerqueti, R., & Lupi, C. (2023). Severe testing of Benford's law. TEST, 32, 677-694. https://doi.org/10.1007/s11749-023-00848-z

Hassler, U., & Hosseinkouchack, M. (2019). Testing the Newcomb-Benford law: Experimental evidence. Applied Economics Letters, 26(21), 1762-1769. https://doi.org/10.1080/13504851.2019.1597248
