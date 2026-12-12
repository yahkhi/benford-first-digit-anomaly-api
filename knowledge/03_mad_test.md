# Mean Absolute Deviation (MAD) and the 0.015 threshold

MAD is the average absolute difference between the observed proportion and Benford's probability of each digit, MAD = (1/k) * sum(|p_i - b_i|), with k = 9 for the first digit (Cerqueti & Lupi, 2023, p. 679, Eq. 2).

For the first digit the nonconformity threshold is 0.015, as proposed by Nigrini (2012, p. 160, as cited in Cerqueti & Lupi, 2023, p. 685) and largely accepted in the applied literature (Cerqueti & Lupi, 2023, p. 679). This API reports nonconformity when MAD is above 0.015. The 0.015 threshold is a widely cited convention, not a result with a proven error rate.

Limits of fixed thresholds: under conformity, the expected MAD becomes smaller as n grows (Cerqueti & Lupi, 2023, p. 684). Fixed thresholds therefore reject too often in small samples and are too lenient in large ones (Cerqueti & Lupi, 2023, p. 684). The authors also argue that such thresholds lack solid statistical foundations (Cerqueti & Lupi, 2023, pp. 679, 690) and leave the choice of a practically relevant threshold to expert judgment (Cerqueti & Lupi, 2023, p. 687).

## References

Cerqueti, R., & Lupi, C. (2023). Severe testing of Benford's law. TEST, 32, 677-694. https://doi.org/10.1007/s11749-023-00848-z
