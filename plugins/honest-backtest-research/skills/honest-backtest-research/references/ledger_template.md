# Research ledger

## Trial counter
Variants tested so far: **N** (including grid searches; ~M excluding them).
Registered out-of-sample tests: K (list with verdicts).
Every result obtained after a data set was burned is optimistic by construction.

## Data status
| Data set | Status | Burned in round | Notes |
|---|---|---|---|
| core assets 2019–now | Burned | 1–17 | |
| <validation set> | Clean | — | reserved for <test> |
| everything after <registration date> | Clean | — | paper trading |
| delisted assets | Unavailable | — | survivorship bias |

## Protocol for each round
Before: cause, data (with status), max number of variants, kill criterion.
After: one row in `research/trials.csv`, updated counter and data status, a short entry below.

## Rounds
### Round N: <question> → <verdict>
- <result in 2–4 bullets, with numbers and CIs>
- Variants: n. Counter: N.

<!-- research/trials.csv header:
round,question,cause,data,variants,key_result,decision,sample
-->
