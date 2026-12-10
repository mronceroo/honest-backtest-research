<!-- Paste into AGENTS.md (Codex, Cursor, other terminal agents) or CLAUDE.md. The full skill is in honest-backtest-research/. -->
## Trading research rules (honest-backtest-research)
When backtesting or "improving" any trading strategy in this repo, follow `plugins/honest-backtest-research/skills/honest-backtest-research/SKILL.md (or wherever you installed it)`. Minimum rules:
1. Each hypothesis states its cause (who loses money and why) and its kill criterion before testing.
2. Update `RESEARCH_LEDGER.md` and `research/trials.csv` every round, including the running count of variants tested.
3. Keep the data status table (clean / burned). Never validate on burned data.
4. Before any validation, write `PREREG_<name>.md` and record hashes with `scripts/prereg_hash.py record`, BEFORE downloading the validation data. Run `verify` right before executing; if it fails, the run doesn't count.
5. All experiments use the single engine; adding a parameter requires its default to pass the regression tests.
6. Test every new measurement on random walks or shuffled data before running it on real data.
7. Before calling a result real, run the reality checks: halves, episodes and leave-top-k-out, permutation of regime filters, benchmarks, power, deflated Sharpe, survivorship.
8. Report failures as clearly as successes, in plain language, with units (% of account, % of price or R).
