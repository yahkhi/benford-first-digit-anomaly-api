# Mean Absolute Deviation (MAD) and the 0.015 threshold

MAD is the average absolute difference between the observed proportion and Benford's probability of each digit, MAD = (1/k) * sum(|p_i - b_i|), with k = 9 for the first digit (Cerqueti & Lupi, 2023, p. 679, Eq. 2). Its proposers argued that it does not depend on the sample size and therefore avoids the excess-power problem (Nigrini, 2012, p. 158, as cited in Cerqueti & Lupi, 2023, p. 679).

Drake and Nigrini (2000) and Nigrini (2012, Table 7.1) proposed fixed MAD thresholds, based on experience with many datasets, that sort data into four classes: close conformity, acceptable conformity, marginally acceptable conformity and nonconformity (as cited in Cerqueti & Lupi, 2023, p. 679). For the first digit the nonconformity threshold is 0.015 (Nigrini, 2012, p. 160, as cited in Cerqueti & Lupi, 2023, p. 685). This API reports nonconformity when MAD is above 0.015 and does not use the other classes.

The 0.015 threshold belongs to the fixed MAD thresholds proposed by Nigrini (2012, p. 160, as cited in Cerqueti & Lupi, 2023, p. 685), which have been largely accepted in the applied literature (Cerqueti & Lupi, 2023, p. 679). Cerqueti and Lupi nevertheless argue that sensitive decisions should not rest on criteria without solid statistical foundations, and that fixed thresholds are no satisfactory answer to the large-n problem (2023, p. 679). The 0.015 threshold used by this API is therefore a widely cited convention, not a result with a proven error rate.

Limits of fixed thresholds: Cerqueti and Lupi (2023, p. 684, Eq. 12) show that under conformity the expected value and the standard deviation of MAD both shrink with the square root of n. Fixed thresholds therefore reject too often in small samples and are too lenient in large ones (p. 684). The authors also argue that the thresholds lack solid statistical foundations (pp. 679, 690), do not necessarily endorse them, and leave the choice of a practically relevant threshold to expert judgment (p. 687). In this project's simulation of exact Benford samples, the mean MAD was close to 0.235 / sqrt(n), in line with that result.

A small MAD does not guarantee that nothing is wrong. In one of their datasets the MAD suggested marginally acceptable conformity although the digits showed a clear preference for round numbers, which the authors consider misleading (Cerqueti & Lupi, 2023, p. 688).

## References

Cerqueti, R., & Lupi, C. (2023). Severe testing of Benford's law. TEST, 32, 677-694. https://doi.org/10.1007/s11749-023-00848-z
