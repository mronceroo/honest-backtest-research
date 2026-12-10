# Reality checks: how to run each one

Run these on the final configuration before calling a result real. Report each one in plain language.

## 1. Halves and years
Split trades at the median entry date and compute the mean and CI per half, plus a per-year table. A result that lives only in one half is regime-dependent.

## 2. Episodes and leave-top-k-out
Sort trades by entry time. A new episode starts when the gap to the previous entry exceeds H (e.g. 72 h on 4h bars). Sum returns per episode. Report:
- the number of episodes and episodes per year;
- the share of total profit from the top episode, as points of the total sum (e.g. "116 of 238 points = 49%"). Do not report it as "116%";
- the mean per episode with a bootstrap CI (resample episodes);
- results after dropping the top 1, 3 and 5 episodes, both per trade and as portfolio CAGR.

`scripts/episodes.py` does this from a trades CSV.

## 3. Time-shift permutation for regime filters
Circularly shift the filter's on/off series by random offsets (more than 6 months, at least 100 shifts), re-run, and compare the real metric with the shifted distribution. The p-value is the share of shifts at or above the real value. This keeps the filter's real block structure and only destroys its timing.

## 4. Benchmarks
Over the same period: buy & hold CAGR, max DD and Sharpe, and the risk-free/stablecoin yield. Also report the share of days with exposure.

## 5. Power
With an annual Sharpe S, the years needed for t ≈ 2 are about (2/S)². Per trade, n ≈ (2·sd/mean)², but only if trades are independent. They usually are not, so use episodes.

## 6. Deflated Sharpe ratio (Bailey & López de Prado)
Expected maximum Sharpe from N trials of pure noise, with annual SR variance about 1/years:
SR0 = sqrt(1/years) · ((1−γ)·Φ⁻¹(1−1/N) + γ·Φ⁻¹(1−1/(N·e))), with γ = 0.5772.
DSR = Φ( (SR − SR0) · sqrt(T−1) / sqrt(1 − skew·SR + (kurt−1)/4 · SR²) ), using daily SR, daily SR0 and T = number of days.
`scripts/deflated_sharpe.py` computes it from a daily equity CSV.

## 7. Survivorship
If the universe is "assets that exist today", say so. It flatters strategies that buy crashes, because the assets that went to zero are missing.

## 8. Test the test
Run every new measurement on random walks or block-shuffled copies first. The expected answer must come out (no effect). If not, fix the measurement or normalise by the shuffled result.
