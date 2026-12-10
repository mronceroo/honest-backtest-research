---
name: honest-backtest-research
description: Research workflow that keeps trading-strategy backtests honest when an agent can test hundreds of variants cheaply. Use it whenever the user wants to backtest, optimise, validate, filter or "improve" a trading strategy or signal (crypto, stocks, futures, forex); asks whether a backtest result is real; wants walk-forward, Monte Carlo, out-of-sample or paper-trading checks; or keeps asking to "try one more filter/parameter". Also use it before downloading new market data for validation, and whenever results look too good. Covers hypotheses with a cause, a research ledger with a trial counter, clean vs burned data, pre-registration with script hashes, a single engine with regression tests, testing the test on random data, reality checks (halves, episodes, deflated Sharpe, survivorship) and a written decision framework.
---

# Honest backtest research

Agents make testing nearly free. That is the danger: with enough variants, one of them looks brilliant by luck, and nothing slows you down from believing it. This skill turns that speed into an advantage by making every experiment leave a trail and every claim face data it has not seen.

Use plain language with the user. Many traders are not statisticians: explain a term the first time you use it (e.g. "confidence interval: the range where the true value probably lies"). Report what failed as clearly as what worked. Disappointing honest results are the product, not a failure of the session.

## The seven guardrails

Apply all of them, in proportion to the size of the question. A one-off exploratory look needs a ledger line. A claim that will drive real money needs the full chain.

### 1. Hypothesis with a cause
Before testing, write one sentence on **who loses money and why**. Example: "Forced sellers capitulate at RSI(14) ≤ 15 on 4h, so price overshoots and mean-reverts." Ideas without a cause can still be explored, but label them *exploratory*; they never count as evidence. When the user proposes "add filter X", ask (or state) the cause and the result that would make you drop it.

### 2. Research ledger and trial counter
Keep `RESEARCH_LEDGER.md` plus `research/trials.csv` (template: `references/ledger_template.md`). Each round gets one row: question, cause, data used, number of variants, key result, decision, in/out-of-sample. Keep a running **count of variants tested**. Update it every round, before reporting results to the user. Files survive context loss; your memory doesn't.

Why the counter matters: it sets the luck threshold. See guardrail 7 and `scripts/deflated_sharpe.py`.

### 3. Data status: clean vs burned
Maintain a table in the ledger with every dataset and its status:
- **Burned**: it has influenced any decision, even just by looking at a chart of results.
- **Nearly clean**: used for a different question only.
- **Clean**: never touched.
- **Unavailable**: e.g. delisted assets (note this as survivorship bias).

You can explore on burned data, but never validate on it. Treat clean data as the scarcest resource in the project. Once a validation uses it, it becomes burned, and the only clean data left is the future (paper trading).

### 4. Pre-registration before downloading
For any test meant as evidence, write `PREREG_<name>.md` **before** downloading or opening the validation data (template: `references/prereg_template.md`). It must contain:
- The frozen rule and every parameter.
- The universe, defined by a mechanical criterion and saved as a file.
- The primary metric.
- Success **and** kill criteria.
- At most 1–3 variants, with a multiple-comparison correction if there is more than one.
- Your prediction.

Then record the SHA-256 of the experiment script and of the engine:

```bash
python scripts/prereg_hash.py record PREREG_x.md src/exp_x.py src/engine.py
python scripts/prereg_hash.py verify PREREG_x.md     # run right before executing
```

If the hashes don't match, the test doesn't count. Write a new registration and say so in the ledger. Append the results, verdict included, to the same PREREG file, and leave the original text untouched.

A genuine bug fix after registration is acceptable only if it is documented in the PREREG with the new hash and an explanation of why it cannot favour the result.

### 5. One engine, with regression tests
Every experiment goes through one simulator module. When you add a parameter, its default must reproduce the old behaviour exactly, and a regression test proves it. Useful tests:
- New engine equals old engine trade by trade on several assets.
- Known reference trade counts.
- Risk caps hold (e.g. no trade loses more than X%).
- A closed filter produces zero entries.
- Shorts-only mode produces only shorts.

If two simulators disagree on the same rule (e.g. 669 vs 597 trades), stop and reconcile before drawing conclusions.

Keep simulator conventions explicit in the module docstring: signal at the bar close, execution at the next open with slippage, fees, funding, stop logic.

### 6. Test the test
Before running any new statistic on real data, run it where the true answer is known:
- **Random walks or block-shuffled copies of each asset** should show no effect (ratio ≈ 1, mean ≈ 0).
- A **planted effect** should be detected.

If a measurement finds an effect on random data, the measurement is biased. Fix it, or normalise the real result by the result on shuffled copies of the same asset. Real case: a "liquidity magnet" test scored 0.91 on random walks, and the cause was a bias plus a bug. It was caught before registration.

### 7. Reality checks and a written decision framework
Before calling any result real, run the battery in `references/reality_checks.md`:
- Split into halves and by year.
- Group trades into **episodes** (entries close in time across assets) and measure per episode. Then drop the top 1, 3 and 5 episodes.
- Time-shift any regime filter (permutation test).
- Compare against benchmarks: buy & hold, and a risk-free or stablecoin yield, on a risk-adjusted basis.
- Run a power analysis: how many years of paper trading are needed.
- Compute the deflated Sharpe ratio using the trial count.
- Note the survivorship bias of the universe.

Then write `DECISION_FRAMEWORK.md` **before** paper or live results arrive (template: `references/decision_framework_template.md`): benchmark, maximum drawdown and pause rule, review by number of independent episodes, kill rule, what gets logged at each signal, and what is not allowed (changing the rule mid-paper, raising risk after a streak).

## Protocol for each new idea the user brings

1. Restate the idea, its cause, and what result would kill it.
2. Check the data status table: which data can answer this honestly?
3. If cheap, run a **diagnostic** first, on burned data and labelled as such. It tells you whether the idea is worth a registered test. It is never evidence by itself.
4. If worth testing: pre-register (max 2 variants), hash, verify, run, append the verdict.
5. Update the ledger, the trial counter and the data status.
6. Report to the user in plain language:
   - A small table.
   - What held up and what didn't.
   - Side findings, such as gap risk or a broken assumption.
   - Whether to continue, and why.

Say "no" to rabbit holes. If an idea fails its registered test, it is closed. A new variant is a new hypothesis, with its own cause and its own registration.

## Reporting conventions
- **Expected value** per trade, with a bootstrap 95% CI. Resample by asset or by episode, not by trade, when trades are clustered.
- **Account-level results** come from a single-account portfolio simulation: max positions, marked to market, compounded. Give CAGR and max drawdown, defined for the user.
- **Units:** state whether figures are % of the account, % of price, or R (multiples of the risk per trade).
- **Costs:** always include fees, slippage and funding. If costs are uncertain, show results at worse costs.
- **Corrections:** if you find an error in an earlier figure, correct it in the files and tell the user explicitly.

## Files this workflow creates
```
RESEARCH_LEDGER.md          # rounds, trial counter, data status table, protocol
research/trials.csv         # one row per round
PREREG_<name>.md            # one per evidence test, with hashes and appended verdict
DECISION_FRAMEWORK.md       # benchmark, limits, review and kill rules
src/engine.py + src/test_engine.py
```

## Bundled resources
- `references/prereg_template.md`: pre-registration template.
- `references/ledger_template.md`: ledger, trial counter and data status table.
- `references/reality_checks.md`: how to run each reality check, with formulas.
- `references/decision_framework_template.md`: decision framework template.
- `scripts/prereg_hash.py`: record and verify script hashes in a PREREG file.
- `scripts/deflated_sharpe.py`: deflated Sharpe ratio from daily returns and the number of trials.
- `scripts/episodes.py`: group trades into episodes and compute per-episode stats, including leave-top-k-out.
