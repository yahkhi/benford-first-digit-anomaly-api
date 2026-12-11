# Fields of an analysis result in this API

Source: this project's code (src/benford/analysis.py), not a publication.

n is the number of values used. counts holds how many values started with each digit 1 to 9. chi2 and p_value come from the chi-square test with 8 degrees of freedom. mad is the mean absolute deviation of the first-digit proportions.

verdict_chi2 is "nonconformity" when p_value is below 0.05, otherwise "conformity". verdict_mad is "nonconformity" when mad is above 0.015, otherwise "conformity". Both are always returned.

recommended_test is "chi2" for fewer than 1000 observations and "mad" otherwise. It tells the reader which verdict to treat as the main one. The API accepts at least 110 numbers.

The language model only explains these numbers. The numbers, the verdicts and the recommendation are computed by code, never by the model.
