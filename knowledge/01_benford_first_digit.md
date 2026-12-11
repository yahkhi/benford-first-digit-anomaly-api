# Benford's law: expected first-digit frequencies and what data fit it

Benford's law states that the first significant digit d of many real collections of numbers appears with relative frequency log10(1 + 1/d), for d = 1, ..., 9 (Cerqueti & Lupi, 2023, p. 678, Eq. 1). Digit 1 is expected in 30.10% of cases and digit 9 in 4.58% (Hassler & Hosseinkouchack, 2019, p. 1762). Computed from the same formula, the expected shares for digits 1 to 9 are 30.1%, 17.6%, 12.5%, 9.7%, 7.9%, 6.7%, 5.8%, 5.1% and 4.6%. The law is not universal, so the first question about any dataset is whether it can be expected to follow it.

## Data that tend to fit

- Wide, smooth distributions. Data tend to look Benford when they span several orders of magnitude and are reasonably smooth on the logarithmic scale; examples are the areas of world states (from 0.4 km2 to 1.7 x 10^7 km2) and world populations (from 50 to 1.3 x 10^9) (Fewster, 2009, p. 28). In Fewster's worst-case analysis, once a distribution spans about four orders of magnitude, a sample of 100 values hardly ever looks clearly non-Benford (Fewster, 2009, p. 31). The populations of Californian cities, spanning more than four integers on the log scale, fit closely (Fewster, 2009, p. 30). Fewster presents this as an intuitive explanation, not a rigorous proof (p. 26).
- Multiplicative and growth processes. Multiplying a Benford variable by an independent positive variable gives a Benford variable (Berger & Hill, 2021, p. 786, Theorem 30), and products of independent continuous random variables converge to Benford's law (Berger & Hill, 2021, p. 791, Theorem 46). Most exponentially growing sequences are Benford (Berger & Hill, 2021, pp. 787, 794). Log-normal data with growing variance and geometric Brownian motion also fit, and they cover many economic and financial situations (Hassler & Hosseinkouchack, 2019, p. 1763).
- Pooled data from many sources. A sample combined from many random distributions converges to Benford's law when the mixing is unbiased with respect to scale or base (Berger & Hill, 2021, p. 793, Theorem 55). This may help explain why Benford's own multi-source dataset fit the law.

## Data that tend not to fit

- Narrow ranges. Data that span only one or two orders of magnitude should not be expected to be Benford; only the number of orders of magnitude counts, not the size of the numbers (Fewster, 2009, p. 29). Powerball jackpots (about 1.5 orders of magnitude) fit only roughly, with too many ones and too few nines (Fewster, 2009, p. 30). Populations of Californian congressional districts, deliberately kept between 583,000 and 773,000, all start with 5, 6 or 7 (Fewster, 2009, p. 30). Adult body heights of 160 to 200 cm are another example (Hassler & Hosseinkouchack, 2019, p. 1764).
- Standard distributions. None of the uniform, exponential, normal or Pareto distributions is exactly Benford, although Pareto and log-normal can come arbitrarily close for some parameters (Berger & Hill, 2021, p. 783). A normal distribution with mean 7 and standard deviation 1 is far from Benford, and no uniform distribution is close to it, however wide (Berger & Hill, 2021, pp. 794-795).
- Number lists that follow a rule. Arithmetic sequences such as the positive integers and the sequence of primes are not Benford (Berger & Hill, 2021, pp. 781, 787-788). A phone directory can easily violate the law (Raimi, 1976, as cited in Fewster, 2009, p. 31).
- Some mixtures. Mixing distributions does not guarantee Benford behavior: a mixture of one distribution on [2, 3] and one on [4, 5] has no values starting with 1 (Berger & Hill, 2021, p. 792).

## Cautions

Large spread and regularity alone are not sufficient (Berger & Hill, 2021, p. 794, Error 3; Hassler & Hosseinkouchack, 2019, p. 1763). A bounded range does not rule the law out: 10^U with U uniform on [0, 1] takes values only between 1 and 10 and is exactly Benford (Berger & Hill, 2021, pp. 782, 794). Rounding changes the distribution of first digits (Hassler & Hosseinkouchack, 2019, p. 1764). There is currently no simple intuitive argument that explains Benford's law in all the settings where it appears (Berger & Hill, 2021, p. 795, Error 4).

## References

Berger, A., & Hill, T. P. (2021). The mathematics of Benford's law: A primer. Statistical Methods & Applications, 30, 779-795. https://doi.org/10.1007/s10260-020-00532-8

Cerqueti, R., & Lupi, C. (2023). Severe testing of Benford's law. TEST, 32, 677-694. https://doi.org/10.1007/s11749-023-00848-z

Fewster, R. M. (2009). A simple explanation of Benford's law. The American Statistician, 63(1), 26-32. https://doi.org/10.1198/tast.2009.0005

Hassler, U., & Hosseinkouchack, M. (2019). Testing the Newcomb-Benford law: Experimental evidence. Applied Economics Letters, 26(21), 1762-1769. https://doi.org/10.1080/13504851.2019.1597248
