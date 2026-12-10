#!/usr/bin/env python3
"""Deflated Sharpe ratio from a daily equity curve.
  python deflated_sharpe.py equity.csv --trials 1330 [--col equity]
The CSV needs a date column (first column) and an equity column."""
import argparse, math
from statistics import NormalDist
import pandas as pd
N = NormalDist()
def dsr(daily_returns, trials):
    d = daily_returns.dropna(); T = len(d); sr = d.mean() / d.std(); years = T / 365.25
    g = 0.5772156649
    sr0_ann = math.sqrt(1 / years) * ((1 - g) * N.inv_cdf(1 - 1 / trials) + g * N.inv_cdf(1 - 1 / (trials * math.e)))
    sr0 = sr0_ann / math.sqrt(365); sk = d.skew(); ku = d.kurt() + 3
    p = N.cdf((sr - sr0) * math.sqrt(T - 1) / math.sqrt(1 - sk * sr + (ku - 1) / 4 * sr ** 2))
    return dict(sharpe_annual=sr * math.sqrt(365), luck_threshold_annual=sr0_ann, deflated_sharpe_prob=p, years=years)
if __name__ == "__main__":
    a = argparse.ArgumentParser(); a.add_argument("csv"); a.add_argument("--trials", type=int, required=True); a.add_argument("--col", default=None)
    x = a.parse_args(); df = pd.read_csv(x.csv, index_col=0, parse_dates=True); col = x.col or df.columns[0]
    e = df[col].resample("1D").last().dropna(); r = dsr(e.pct_change(), x.trials)
    print(f"Annual Sharpe {r['sharpe_annual']:.2f} | best Sharpe expected from luck after {x.trials} trials {r['luck_threshold_annual']:.2f} | "
          f"probability the edge is real (DSR) {r['deflated_sharpe_prob']*100:.1f}% | {r['years']:.1f} years")
