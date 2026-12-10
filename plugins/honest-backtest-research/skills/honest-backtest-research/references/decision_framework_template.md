# Decision framework (written BEFORE paper/live results)

## 1. Benchmark
- Minimum bar: risk-free / stablecoin yield (~X%/yr, drawdown ~0). If the strategy doesn't clearly beat it after costs, it isn't worth the risk.
- Risk reference: buy & hold of the underlying (CAGR, max DD). Compare return per unit of drawdown.

## 2. Risk limits
- Max loss per trade: X% of the account. Max open positions: N.
- Max tolerable account drawdown: Y% → full pause and review; resume only with an understood cause.

## 3. Review cadence (episodes, not trades)
- Episode = signals less than H hours apart. Expected ~E per year.
- Review after K episodes in paper: compare the mean per episode with the historical value (with its CI).
- **Kill** if: <mean per episode < 0 after K episodes> or <sum of the last 5 episodes < −Z%>.

## 4. Logged at every signal
Signal price, theoretical entry, actual book (spread and depth at ±0.5%), whether the computed size would fill without moving price, and the exit reason.

## 5. Not allowed
- Changing the rule while it is in paper. A new idea is a new registered hypothesis tracked separately.
- Raising leverage or risk per trade after a good streak.
