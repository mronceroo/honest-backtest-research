#!/usr/bin/env python3
"""Group trades into episodes and report per-episode statistics.
  python episodes.py trades.csv --time entry_time --ret ret_pct [--gap-hours 72]
ret_pct = trade result as % of the account (or R). Trades whose entries are within gap-hours of the previous one share an episode."""
import argparse, numpy as np, pandas as pd
a = argparse.ArgumentParser(); a.add_argument("csv"); a.add_argument("--time", required=True); a.add_argument("--ret", required=True); a.add_argument("--gap-hours", type=float, default=72)
x = a.parse_args(); T = pd.read_csv(x.csv, parse_dates=[x.time]).sort_values(x.time).reset_index(drop=True)
T["ep"] = (T[x.time].diff() > pd.Timedelta(hours=x.gap_hours)).cumsum()
E = T.groupby("ep").agg(start=(x.time, "min"), n=(x.ret, "size"), total=(x.ret, "sum")).sort_values("total", ascending=False)
yrs = max((T[x.time].max() - T[x.time].min()).days / 365.25, 1e-9); tot = T[x.ret].sum(); rng = np.random.default_rng(0)
bs = [rng.choice(E.total.values, len(E)).mean() for _ in range(5000)]
print(f"trades {len(T)} | episodes {len(E)} ({len(E)/yrs:.1f}/yr) | total {tot:.2f}")
print(f"mean per episode {E.total.mean():.2f} [95% CI {np.percentile(bs,2.5):.2f}; {np.percentile(bs,97.5):.2f}]")
for r in E.head(5).itertuples():
    share = r.total / tot * 100 if tot else float("nan")
    print(f"  top: {r.start:%Y-%m-%d} n={r.n} = {r.total:.1f} of {tot:.1f} points ({share:.0f}% of the total)")
for k in (1, 3, 5):
    rest = T[~T.ep.isin(E.index[:k])][x.ret]; print(f"without top {k}: mean per trade {rest.mean():.3f}, total {rest.sum():.2f}")
