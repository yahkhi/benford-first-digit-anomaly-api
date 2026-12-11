"""Monte-Carlo simulation of first-digit test thresholds.

Draws samples that follow Benford's law exactly and checks how often
(a) Nigrini's fixed MAD thresholds and (b) Pearson's chi-square test
still flag them as nonconforming. The result justifies the sample-size
threshold (MAD_MIN_N) at which the API switches the recommended test
from chi-square to MAD.

Run from the project root (Benford_law_API) via uv run python scripts/simulate_thresholds.py"""

import numpy as np
import pandas as pd
from scipy import stats

BENFORD = np.log10(1 + 1 / np.arange(1, 10))
SAMPLE_SIZES = [100, 250, 500, 1000, 1500, 2500, 5000, 10000]
RUNS = 20_000
SEED = 0

# For conforming data E(MAD_n) ~ C / sqrt(n)   (Cerqueti, R., & Lupi, C. (2023). Severe testing of Benford’s law: R. Cerqueti, C. Lupi. Test, 32(2), 677-694., wzór 12)
C = np.sqrt(2 * BENFORD * (1 - BENFORD) / np.pi).sum() / 9


def simulate(n: int, runs: int, rng: np.random.Generator) -> dict[str, float]:
    freq = rng.multinomial(n, BENFORD, size=runs) / n
    mad = np.abs(freq - BENFORD).mean(axis=1)
    chi2 = n * ((freq - BENFORD) ** 2 / BENFORD).sum(axis=1)
    p_value = stats.chi2.sf(chi2, df=8)
    return {
        "expected_mad": C / np.sqrt(n),
        "mean_mad": mad.mean(),
        "mad_above_0.006": (mad > 0.006).mean(),
        "mad_above_0.012": (mad > 0.012).mean(),
        "mad_above_0.015": (mad > 0.015).mean(),
        "chi2_rejects": (p_value < 0.05).mean(),
    }


def main() -> None:
    rng = np.random.default_rng(SEED)
    rows = [{"n": n, **simulate(n, RUNS, rng)} for n in SAMPLE_SIZES]
    table = pd.DataFrame(rows).set_index("n")
    print(f"Samples drawn from exact Benford law, {RUNS} runs per n\n")
    print(table.round(4).to_string())


if __name__ == "__main__":
    main()
