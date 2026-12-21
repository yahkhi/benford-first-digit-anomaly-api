# Chi-square test for the first digit

The chi-square statistic measures how far the observed first-digit frequencies are from the frequencies expected under Benford's law. For each digit, the difference between the observed and the expected frequency is squared, so that positive and negative differences do not cancel each other out, and then divided by the frequency expected under Benford's law. After that, the nine results are added up and the sum is multiplied by the number of observations n (Hassler & Hosseinkouchack, 2019, p. 1765; Cerqueti & Lupi, 2023, p. 684, Eq. 15).

The test reports nonconformity when the p-value is below the significance level, which this API sets to 5%.

## References

Cerqueti, R., & Lupi, C. (2023). Severe testing of Benford's law. TEST, 32, 677-694. https://doi.org/10.1007/s11749-023-00848-z

Hassler, U., & Hosseinkouchack, M. (2019). Testing the Newcomb-Benford law: Experimental evidence. Applied Economics Letters, 26(21), 1762-1769. https://doi.org/10.1080/13504851.2019.1597248
