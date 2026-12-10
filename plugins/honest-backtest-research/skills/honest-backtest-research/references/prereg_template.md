# Pre-registration: <test name> (Round N)

Date: YYYY-MM-DD, written BEFORE downloading or viewing the validation data.

## Question and cause
<One sentence: who loses money and why. What this test decides.>

## Frozen rule
<Every parameter: entry, exit, stop, sizing, filters, costs. Name the engine module and the config.>

## Data
- Universe: <mechanical criterion>, saved in `<file>` (N tickers). Use every asset that meets the minimum history requirement; no exclusions after seeing results.
- Period / timeframe: <...>
- Data status before this test: clean / nearly clean (why).

## Variants (max 2–3)
- Control: <...>
- Variant A: <...>
- Multiple-comparison correction: <e.g. Bonferroni, 97.5% CI for 2 variants>

## Primary metric and criteria
- Primary metric: <e.g. mean return per trade in R, bootstrap 95% CI resampling by asset>
- **Success:** <exact condition>
- **Kill:** <exact condition and what gets dropped>
- Informative only (not criteria): <...>

## Prediction
<What you expect, and why.>

## Hashes
<!-- filled by: python scripts/prereg_hash.py record PREREG_x.md <files...> -->

---
## Result (appended after running; text above is never edited)
<Table, verdict, side findings, hash verification line.>
