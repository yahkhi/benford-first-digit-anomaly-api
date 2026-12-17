# Chi-square test for the first digit

The chi-square statistic measures how far the observed first-digit frequencies are from the frequencies expected under Benford's law. For each digit, the difference between the observed and the expected frequency is squared, so that positive and negative differences do not cancel each other out, and then divided by the frequency expected under Benford's law. After that, the nine results are added up and the sum is multiplied by the number of observations n (Hassler & Hosseinkouchack, 2019, p. 1765; Cerqueti & Lupi, 2023, p. 684, Eq. 15).

Limitations of the 5% significance level: the test reports nonconformity when the p-value is below the significance level, which this API sets to 5%. This 5% level is a conventional significance level (Cowles & Davis, 1982) and a common reference point in the Benford literature (Fewster, 2009, p. 31; Hassler & Hosseinkouchack, 2019, p. 1766, Table 1). It is a convention rather than a result: Berkson (1938, p. 530) already called P = 0.05 an arbitrary limit. In this API alpha = 0.05 is a setting (`chi2_alpha`), not a result derived from data.

## References

Berkson, J. (1938). Some difficulties of interpretation encountered in the application of the chi-square test. Journal of the American Statistical Association, 33(203), 526-536. https://doi.org/10.1080/01621459.1938.10502329

Cerqueti, R., & Lupi, C. (2023). Severe testing of Benford's law. TEST, 32, 677-694. https://doi.org/10.1007/s11749-023-00848-z

Cowles, M., & Davis, C. (1982). On the origins of the .05 level of statistical significance. American Psychologist, 37(5), 553-558. https://doi.org/10.1037/0003-066X.37.5.553

Fewster, R. M. (2009). A simple explanation of Benford's law. The American Statistician, 63(1), 26-32. https://doi.org/10.1198/tast.2009.0005

Hassler, U., & Hosseinkouchack, M. (2019). Testing the Newcomb-Benford law: Experimental evidence. Applied Economics Letters, 26(21), 1762-1769. https://doi.org/10.1080/13504851.2019.1597248
