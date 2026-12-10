"""Symulacja Monte Carlo progów testu pierwszej cyfry.

Losuje próbki, które dokładnie spełniają prawo Benforda, i sprawdza, jak często
(a) stałe progi MAD według Nigriniego oraz (b) test chi-kwadrat Pearsona uznają
je  mimo to za niezgodne. Wynik ma uzasadnić próg liczebności próby (MAD_MIN_N),
przy którym API zmienia zalecany test z chi-kwadrat na MAD.

Uruchomienie z głównego folderu projektu Benford_law_API:
    uv run python scripts/simulate_thresholds.py
"""

import numpy as np
from scipy import stats

BENFORD = np.log10(1 + 1 / np.arange(1, 10))
SAMPLE_SIZES = [100, 250, 500, 1000, 1500, 2500, 5000, 10000]
RUNS = 20_000
SEED = 0

# Przy zgodności E(MAD_n) ~ C / sqrt(n)  (Cerqueti, R., & Lupi, C. (2023). Severe testing of Benford’s law: R. Cerqueti, C. Lupi. Test, 32(2), 677-694., wzór 12)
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
    print(f"Samples drawn from exact Benford law, {RUNS} runs per n\n")
    print("| n | E(MAD) | MAD>0.006 | MAD>0.012 | MAD>0.015 | chi2 p<0.05 |")
    print("|---|---|---|---|---|---|")
    for n in SAMPLE_SIZES:
        r = simulate(n, RUNS, rng)
        print(
            f"| {n} | {r['mean_mad']:.4f} | {r['mad_above_0.006']:.1%} "
            f"| {r['mad_above_0.012']:.1%} | {r['mad_above_0.015']:.1%} "
            f"| {r['chi2_rejects']:.1%} |"
        )


if __name__ == "__main__":
    main()
