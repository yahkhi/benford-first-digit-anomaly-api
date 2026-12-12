# Chi-square test for the first digit

Pearson's chi-square statistic compares the observed first-digit proportions with Benford's probabilities. Under conformity it follows a chi-square distribution with 8 degrees of freedom for the nine first digits (Cerqueti & Lupi, 2023, pp. 684-685, Eq. 15).

When the data follow Benford's law exactly, the test at the 5% level rejects in about 5% of samples, for n between 100 and 1000 (Hassler & Hosseinkouchack, 2019, p. 1766, Table 1). This project's own simulation gives 4.8% to 5.1% in the same range.

Large samples: with very many observations the p-value tends to be small, i.e. the test tends to report nonconformity, even when the deviation is practically unimportant (Berkson, 1938, pp. 526-527; Cerqueti & Lupi, 2023, p. 678). A small p-value at a large n therefore shows that a deviation is detectable, not that it is large (Cerqueti & Lupi, 2023, p. 679).

The 5% level is a conventional significance level (Cowles & Davis, 1982) and the usual reference point in the Benford literature (Fewster, 2009, p. 31; Hassler & Hosseinkouchack, 2019, p. 1766, Table 1). It is a convention rather than a result: Berkson (1938, p. 530) already called P = 0.05 an arbitrary limit. In this API alpha = 0.05 is a setting (`chi2_alpha`), not a result derived from data.

## References

Berkson, J. (1938). Some difficulties of interpretation encountered in the application of the chi-square test. Journal of the American Statistical Association, 33(203), 526-536. https://doi.org/10.1080/01621459.1938.10502329

Cerqueti, R., & Lupi, C. (2023). Severe testing of Benford's law. TEST, 32, 677-694. https://doi.org/10.1007/s11749-023-00848-z

Cowles, M., & Davis, C. (1982). On the origins of the .05 level of statistical significance. American Psychologist, 37(5), 553-558. https://doi.org/10.1037/0003-066X.37.5.553

Fewster, R. M. (2009). A simple explanation of Benford's law. The American Statistician, 63(1), 26-32. https://doi.org/10.1198/tast.2009.0005

Hassler, U., & Hosseinkouchack, M. (2019). Testing the Newcomb-Benford law: Experimental evidence. Applied Economics Letters, 26(21), 1762-1769. https://doi.org/10.1080/13504851.2019.1597248
